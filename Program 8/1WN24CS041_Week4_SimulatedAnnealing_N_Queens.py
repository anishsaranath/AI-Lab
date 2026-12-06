
import random
import math


def initial_state(n):
    return [random.randint(0, n - 1) for _ in range(n)]


def compute_cost(state):
    n = len(state)
    conflicts = 0

    for i in range(n):
        for j in range(i + 1, n):
            if state[i] == state[j] or abs(state[i] - state[j]) == abs(i - j):
                conflicts += 1

    return conflicts


def random_neighbour(state):
    next_state = state.copy()

    col = random.randint(0, len(state) - 1)
    new_row = random.randint(0, len(state) - 1)

    while new_row == state[col]:
        new_row = random.randint(0, len(state) - 1)

    next_state[col] = new_row

    return next_state


def simulated_annealing(n, T0=100, alpha=0.995,
                        Tmin=0.01, max_restarts=100):

    best_state = None
    best_cost = float('inf')

    for restart in range(max_restarts):

        current = initial_state(n)
        current_cost = compute_cost(current)

        T = T0

        if current_cost < best_cost:
            best_state = current.copy()
            best_cost = current_cost

        while T > Tmin:

            next_state = random_neighbour(current)
            next_cost = compute_cost(next_state)

            delta = current_cost - next_cost

            if delta > 0:
                current = next_state
                current_cost = next_cost

            else:
                probability = math.exp(delta / T)

                if random.random() < probability:
                    current = next_state
                    current_cost = next_cost

            if current_cost < best_cost:
                best_state = current.copy()
                best_cost = current_cost

            if current_cost == 0:
                return current, restart + 1

            T = alpha * T

    if best_cost == 0:
        return best_state, max_restarts

    return None, max_restarts


def print_board(state):

    if state is None:
        print("No solution found.")
        return

    n = len(state)

    for row in range(n):
        line = ""

        for col in range(n):
            if state[col] == row:
                line += " Q "
            else:
                line += " . "

        print(line)


if __name__ == "__main__":

    print("Enter n:")
    n = int(input())

    print(f"Solving {n}-Queens using Simulated Annealing...")

    solution, restarts = simulated_annealing(n)

    if solution:
        print("\nSolution found within schedule limitations:\n")
        print_board(solution)

        print("\nState Array Representation:", solution)

    else:
        print("\nNo solution found within the schedule limitations.")

    print("ANISH SARANATH")
    print("1WN24CS041")
