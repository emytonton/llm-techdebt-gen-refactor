import collections

class EightPuzzle:
    """
    This class is an implementation of the classic 8-puzzle game, including methods 
    for finding the blank tile, making moves, getting possible moves, and solving 
    the puzzle using a breadth-first search algorithm.
    """

    # Constants to reduce magic numbers and improve maintainability
    GRID_SIZE = 3
    GOAL_STATE = [[1, 2, 3], [4, 5, 6], [7, 8, 0]]
    DIRECTIONS = {
        'up': (-1, 0),
        'down': (1, 0),
        'left': (0, -1),
        'right': (0, 1)
    }

    def __init__(self, initial_state):
        """
        Initializing the initial state of Eight Puzzle Game.
        :param initial_state: a 3*3 size list of Integer, stores the initial state
        """
        self.initial_state = initial_state
        self.goal_state = self.GOAL_STATE

    def find_blank(self, state):
        """
        Find the blank position of current state, which is the 0 element.
        :param state: a 3*3 size list of Integer, stores the current state.
        :return i, j: two Integers, represent the coordinate of the blank block.
        """
        for i in range(self.GRID_SIZE):
            for j in range(self.GRID_SIZE):
                if state[i][j] == 0:
                    return i, j
        return None

    def move(self, state, direction):
        """
        Find the blank block, then makes the board moves forward the given direction.
        :param state: a 3*3 size list of Integer, stores the state before moving.
        :param direction: str, only has 4 direction 'up', 'down', 'left', 'right'
        :return new_state: a 3*3 size list of Integer, stores the state after moving.
        """
        if direction not in self.DIRECTIONS:
            return state

        r, c = self.find_blank(state)
        dr, dc = self.DIRECTIONS[direction]
        nr, nc = r + dr, c + dc

        # Create a deep copy of the state to avoid modifying the original
        new_state = [row[:] for row in state]
        # Swap the blank tile with the target tile
        new_state[r][c], new_state[nr][nc] = new_state[nr][nc], new_state[r][c]
        
        return new_state

    def get_possible_moves(self, state):
        """
        According the current state, find all the possible moving directions.
        :param state: a 3*3 size list of Integer, stores the current state.
        :return moves: a list of str, store all the possible moving directions.
        """
        r, c = self.find_blank(state)
        moves = []
        
        if r > 0:
            moves.append('up')
        if r < self.GRID_SIZE - 1:
            moves.append('down')
        if c > 0:
            moves.append('left')
        if c < self.GRID_SIZE - 1:
            moves.append('right')
            
        return moves

    def _to_tuple(self, state):
        """Helper method to convert a 2D list to a hashable tuple of tuples."""
        return tuple(tuple(row) for row in state)

    def solve(self):
        """
        Use BFS algorithm to find the path solution which makes the initial state to the goal state.
        :return path: list of str, the solution to the goal state.
        """
        # Use collections.deque for O(1) popleft() operations
        open_list = collections.deque([(self.initial_state, [])])
        visited = set()
        
        # Mark initial state as visited immediately to prevent redundant queue entries
        visited.add(self._to_tuple(self.initial_state))
        
        while open_list:
            current_state, path = open_list.popleft()
            
            # Check if goal state is reached
            if current_state == self.goal_state:
                return path
            
            # Find all possible moves and generate new states
            for move_dir in self.get_possible_moves(current_state):
                new_state = self.move(current_state, move_dir)
                state_tuple = self._to_tuple(new_state)
                
                if state_tuple not in visited:
                    visited.add(state_tuple)
                    open_list.append((new_state, path + [move_dir]))
        
        return None # Return None if no solution is found
