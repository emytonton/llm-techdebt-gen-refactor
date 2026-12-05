import collections

class EightPuzzle:
    """
    This class is an implementation of the classic 8-puzzle game, including methods for finding the blank tile, making moves, getting possible moves, and solving the puzzle using a breadth-first search algorithm.
    """

    def __init__(self, initial_state):
        """
        Initializing the initial state of Eight Puzzle Game, stores in attribute self.initial_state.
        And set the goal state of this game, stores in self.goal_state. In this case, set the size as 3*3
        :param initial_state: a 3*3 size list of Integer, stores the initial state
        """
        self.initial_state = initial_state
        self.goal_state = [[1, 2, 3], [4, 5, 6], [7, 8, 0]]

    def find_blank(self, state):
        """
        Find the blank position of current state, which is the 0 element.
        :param state: a 3*3 size list of Integer, stores the current state.
        :return i, j: two Integers, represent the coordinate of the blank block.
        >>> eightPuzzle = EightPuzzle([[2, 3, 4], [5, 8, 1], [6, 0, 7]])
        >>> eightPuzzle.find_blank([[2, 3, 4], [5, 8, 1], [6, 0, 7]])
        (2, 1)
        """
        for i in range(3):
            for j in range(3):
                if state[i][j] == 0:
                    return i, j

    def move(self, state, direction):
        """
        Find the blank block, then makes the board moves forward the given direction.
        :param state: a 3*3 size list of Integer, stores the state before moving.
        :param direction: str, only has 4 direction 'up', 'down', 'left', 'right'
        :return new_state: a 3*3 size list of Integer, stores the state after moving.
        >>> eightPuzzle.move([[2, 3, 4], [5, 8, 1], [6, 0, 7]], 'left')
        [[2, 3, 4], [5, 8, 1], [0, 6, 7]]
        """
        r, c = self.find_blank(state)
        # Create a deep copy of the state to avoid modifying the original
        new_state = [row[:] for row in state]
        
        if direction == 'up':
            nr, nc = r - 1, c
        elif direction == 'down':
            nr, nc = r + 1, c
        elif direction == 'left':
            nr, nc = r, c - 1
        elif direction == 'right':
            nr, nc = r, c + 1
        else:
            return state

        # Swap the blank tile with the target tile
        new_state[r][c], new_state[nr][nc] = new_state[nr][nc], new_state[r][c]
        return new_state

    def get_possible_moves(self, state):
        """
        According the current state, find all the possible moving directions. Only has 4 direction 'up', 'down', 'left', 'right'.
        :param state: a 3*3 size list of Integer, stores the current state.
        :return moves: a list of str, store all the possible moving directions according to the current state.
        >>> eightPuzzle.get_possible_moves([[2, 3, 4], [5, 8, 1], [6, 0, 7]])
        ['up', 'left', 'right']
        """
        r, c = self.find_blank(state)
        moves = []
        if r > 0:
            moves.append('up')
        if r < 2:
            moves.append('down')
        if c > 0:
            moves.append('left')
        if c < 2:
            moves.append('right')
        return moves

    def solve(self):
        """
        Use BFS algorithm to find the path solution which makes the initial state to the goal method.
        Maintain a list as a queue, named as open_list, append the initial state.
        Always visit and pop the 0 index element, invoke get_possible_moves method find all the possible directions.
        Traversal the possible_moves list and invoke move method to get several new states.Then append them.
        redo the above steps until the open_list is empty or the state has changed to the goal state.
        :return path: list of str, the solution to the goal state.
        >>> eightPuzzle = EightPuzzle([[1, 2, 3], [4, 5, 6], [7, 0, 8]])
        >>> eightPuzzle.solve()
        ['right']
        """
        # open_list stores tuples of (current_state, path_taken)
        open_list = [(self.initial_state, [])]
        # visited stores states as tuples of tuples to be hashable
        visited = set()
        
        while open_list:
            # Pop the 0 index element as requested
            current_state, path = open_list.pop(0)
            
            # Check if goal state is reached
            if current_state == self.goal_state:
                return path
            
            # Convert state to hashable format for visited set
            state_tuple = tuple(tuple(row) for row in current_state)
            if state_tuple in visited:
                continue
            visited.add(state_tuple)
            
            # Find all possible moves and generate new states
            possible_moves = self.get_possible_moves(current_state)
            for move_dir in possible_moves:
                new_state = self.move(current_state, move_dir)
                # Only add to queue if the state hasn't been visited
                if tuple(tuple(row) for row in new_state) not in visited:
                    open_list.append((new_state, path + [move_dir]))
        
        return None # Return None if no solution is found
