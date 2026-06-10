import heapq
from typing import List, Tuple, Optional
class PuzzleState:
    def __init__(self, board: List[List[int]], parent=None, move="", g=0):
        self.board = board
        self.parent = parent
        self.move = move
        self.g = g  
        self.h = self.calculate_heuristic() 
        self.f = self.g + self.h  
        self.blank_pos = self.find_blank()    
    def find_blank(self) -> Tuple[int, int]:
        for i in range(3):
            for j in range(3):
                if self.board[i][j] == 0:
                    return (i, j)
        return (0, 0)    
    def calculate_heuristic(self) -> int:
        """Manhattan distance heuristic"""
        distance = 0
        for i in range(3):
            for j in range(3):
                if self.board[i][j] != 0:
                    value = self.board[i][j]
                    target_row = (value - 1) // 3
                    target_col = (value - 1) % 3
                    distance += abs(i - target_row) + abs(j - target_col)
        return distance    
    def get_neighbors(self) -> List['PuzzleState']:
        neighbors = []
        row, col = self.blank_pos
        moves = [(-1, 0, "UP"), (1, 0, "DOWN"), (0, -1, "LEFT"), (0, 1, "RIGHT")]       
        for dr, dc, move_name in moves:
            new_row, new_col = row + dr, col + dc
            if 0 <= new_row < 3 and 0 <= new_col < 3:
                new_board = [row[:] for row in self.board]
                new_board[row][col], new_board[new_row][new_col] = \
                    new_board[new_row][new_col], new_board[row][col]
                neighbors.append(PuzzleState(new_board, self, move_name, self.g + 1))       
        return neighbors   
    def is_goal(self) -> bool:
        goal = [[1, 2, 3], [4, 5, 6], [7, 8, 0]]
        return self.board == goal   
    def __lt__(self, other):
        return self.f < other.f   
    def __eq__(self, other):
        return self.board == other.board   
    def __hash__(self):
        return hash(str(self.board))
def a_star(initial_state: List[List[int]]) -> Optional[List[str]]:
    start = PuzzleState(initial_state)   
    if start.is_goal():
        return []   
    open_set = []
    heapq.heappush(open_set, start)
    closed_set = set()    
    while open_set:
        current = heapq.heappop(open_set)        
        if current.is_goal():
            path = []
            while current.parent:
                path.append(current.move)
                current = current.parent
            return path[::-1]        
        closed_set.add(hash(current))       
        for neighbor in current.get_neighbors():
            if hash(neighbor) in closed_set:
                continue
            heapq.heappush(open_set, neighbor)    
    return None
def print_board(board: List[List[int]]):
    for row in board:
        print(" ".join(str(x) if x != 0 else "_" for x in row))
    print()
# Example usage
if __name__ == "__main__":
    # Initial state (0 represents the blank space)
    initial = [
        [1, 2, 3],
        [4, 0, 6],
        [7, 5, 8]
    ]    
    print("Initial State:")
    print_board(initial)    
    solution = a_star(initial)    
    if solution:
        print(f"Solution found in {len(solution)} moves:")
        print(" -> ".join(solution))
    else:
        print("No solution found!")