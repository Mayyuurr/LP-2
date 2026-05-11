import heapq

class BoardState:
    def __init__(self, queens, n):
        self.queens = queens  # List of column indices for each row
        self.n = n
        self.g = len(queens)  # Cost: number of queens already placed
        self.h = self.calculate_heuristic()
        self.f = self.g + self.h

    def calculate_heuristic(self):
        # Heuristic: Remaining queens to be placed
        return self.n - len(self.queens)

    def is_valid(self, col):
        row = len(self.queens)
        for r, c in enumerate(self.queens):
            # Check column and diagonals
            if c == col or abs(c - col) == abs(r - row):
                return False
        return True

    def __lt__(self, other):
        return self.f < other.f

def solve_4_queens():
    n = 4
    # Priority Queue stores (f_score, BoardState)
    start_state = BoardState([], n)
    pq = [(start_state.f, start_state)]
    
    while pq:
        _, current_state = heapq.heappop(pq)

        # Goal check: All queens placed
        if len(current_state.queens) == n:
            return current_state.queens

        # Generate children (try placing a queen in each column of the next row)
        for col in range(n):
            if current_state.is_valid(col):
                new_queens = current_state.queens + [col]
                child_state = BoardState(new_queens, n)
                heapq.heappush(pq, (child_state.f, child_state))

    return None

def print_board(solution):
    if not solution:
        print("No solution found.")
        return
    for col in solution:
        row_str = [" . "] * len(solution)
        row_str[col] = " Q "
        print("".join(row_str))

# Execution
solution = solve_4_queens()
print(f"Solution Found: {solution}")
print_board(solution)