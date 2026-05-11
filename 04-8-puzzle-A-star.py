import heapq

class PuzzleState:
    def __init__(self, board, goal, moves=0, parent=None):
        self.board = board
        self.goal = goal
        self.moves = moves
        self.parent = parent
        self.blank_pos = self.board.index(0)
        self.h = self.calculate_manhattan()
        self.f = self.moves + self.h

    def calculate_manhattan(self):
        distance = 0
        for i in range(len(self.board)):
            if self.board[i] != 0:
                # Current position
                curr_row, curr_col = divmod(i, 3)
                # Goal position
                goal_idx = self.goal.index(self.board[i])
                goal_row, goal_col = divmod(goal_idx, 3)
                distance += abs(curr_row - goal_row) + abs(curr_col - goal_col)
        return distance

    def get_neighbors(self):
        neighbors = []
        row, col = divmod(self.blank_pos, 3)
        # Up, Down, Left, Right
        moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        
        for dr, dc in moves:
            nr, nc = row + dr, col + dc
            if 0 <= nr < 3 and 0 <= nc < 3:
                new_blank = nr * 3 + nc
                new_board = list(self.board)
                # Swap blank with neighbor
                new_board[self.blank_pos], new_board[new_blank] = new_board[new_blank], new_board[self.blank_pos]
                neighbors.append(PuzzleState(tuple(new_board), self.goal, self.moves + 1, self))
        return neighbors

    def __lt__(self, other):
        return self.f < other.f

def solve_8_puzzle(start_board):
    goal_board = (1, 2, 3, 4, 5, 6, 7, 8, 0)
    start_state = PuzzleState(tuple(start_board), goal_board)
    
    pq = [start_state]
    visited = {start_state.board: start_state.moves}

    while pq:
        current = heapq.heappop(pq)

        if current.board == goal_board:
            return reconstruct_path(current)

        for neighbor in current.get_neighbors():
            if neighbor.board not in visited or neighbor.moves < visited[neighbor.board]:
                visited[neighbor.board] = neighbor.moves
                heapq.heappush(pq, neighbor)
    return None

def reconstruct_path(state):
    path = []
    while state:
        path.append(state.board)
        state = state.parent
    return path[::-1]

def print_puzzle(board):
    for i in range(0, 9, 3):
        print(f"{board[i]} {board[i+1]} {board[i+2]}")
    print("-----")

# Example Usage:
# 0 is the blank tile
initial = [1, 2, 3, 4, 0, 6, 7, 5, 8]
solution_path = solve_8_puzzle(initial)

if solution_path:
    print(f"Solved in {len(solution_path) - 1} moves!\n")
    for step in solution_path:
        print_puzzle(step)
else:
    print("No solution possible.")