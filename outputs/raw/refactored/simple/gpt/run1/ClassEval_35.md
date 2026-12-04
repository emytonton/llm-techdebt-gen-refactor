```python
from collections import deque
from typing import List, Tuple, Optional, Set, Deque

class EightPuzzle:
    """
    Implementation of the classic 8-puzzle game with BFS solver.
    """

    # Constants for grid size and directions
    SIZE = 3
    DIRECTIONS = {
        'up': (-1, 0),
        'down': (1, 0),
        'left': (0, -1),
        'right': (0, 1)
    }
    GOAL_STATE_TUPLE = ((1, 2, 3), (4, 5, 6), (7, 8, 0))

    def __init__(self, initial_state: List[List[int]]):
        """
        Initialize the puzzle with the given initial state.
        :param initial_state: 3x3 list of integers representing the initial board.
        """
        self.initial_state = initial_state
        self.goal_state = [[1, 2, 3], [4, 5, 6], [7, 8, 0]]
        # Internal tuple representation for efficient hashing and comparison
        self._initial_state_tuple = self._to_tuple(initial_state)

    @staticmethod
    def _to_tuple(state: List[List[int]]) -> Tuple[Tuple[int, ...], ...]:
        """Convert a list of lists to a tuple of tuples."""
        return tuple(tuple(row) for row in state)

    @staticmethod
    def _to_list(state_tuple: Tuple[Tuple[int, ...], ...]) -> List[List[int]]:
        """Convert a tuple of tuples to a list of lists."""
        return [list(row) for row in state_tuple]

    @staticmethod
    def _find_blank_in_tuple(state: Tuple[Tuple[int, ...], ...]) -> Tuple[int, int]:
        """Find the blank (0) position in a tuple state."""
        for i, row in enumerate(state):
            for j, val in enumerate(row):
                if val == 0:
                    return i, j
        raise ValueError("Blank tile (0) not found in state")

    def find_blank(self, state: List[List[int]]) -> Optional[Tuple[int, int]]:
        """
        Find the blank position (0) in the given state.
        :param state: 3x3 list of integers.
        :return: (row, col) of the blank, or None if not found.
        """
        for i in range(self.SIZE):
            for j in range(self.SIZE):
                if state[i][j] == 0:
                    return i, j
        return None

    def move(self, state: List[List[int]], direction: str) -> List[List[int]]:
        """
        Return a new state after moving the blank in the given direction.
        :param state: Current 3x3 board.
        :param direction: One of 'up', 'down', 'left', 'right'.
        :return: New board state as list of lists.
        """
        if direction not in self.DIRECTIONS:
            return [row[:] for row in state]  # Return copy if invalid direction

        i, j = self.find_blank(state)
        if i is None:
            return [row[:] for row in state]

        di, dj = self.DIRECTIONS[direction]
        ni, nj = i + di, j + dj

        if 0 <= ni < self.SIZE and 0 <= nj < self.SIZE:
            new_state = [row[:] for row in state]
            new_state[i][j], new_state[ni][nj] = new_state[ni][nj], new_state[i][j]
            return new_state
        return [row[:] for row in state]  # Return copy if move is invalid

    def get_possible_moves(self, state: List[List[int]]) -> List[str]:
        """
        Get all valid move directions from the current state.
        :param state: Current 3x3 board.
        :return: List of valid direction strings.
        """
        i, j = self.find_blank(state)
        if i is None:
            return []

        moves = []
        for direction, (di, dj) in self.DIRECTIONS.items():
            ni, nj = i + di, j + dj
            if 0 <= ni < self.SIZE and 0 <= nj < self.SIZE:
                moves.append(direction)
        return moves

    def solve(self) -> List[str]:
        """
        Solve the puzzle using BFS and return the sequence of moves.
        :return: List of direction strings representing the solution path.
        """
        if self._initial_state_tuple == self.GOAL_STATE_TUPLE:
            return []

        queue: Deque[Tuple[Tuple[Tuple[int, ...], ...], List[str]]] = deque()
        queue.append((self._initial_state_tuple, []))
        visited: Set[Tuple[Tuple[int, ...], ...]] = {self._initial_state_tuple}

        while queue:
            current_state, path = queue.popleft()

            if current_state == self.GOAL_STATE_TUPLE:
                return path

            blank_i, blank_j = self._find_blank_in_tuple(current_state)

            for direction, (di, dj) in self.DIRECTIONS.items():
                ni, nj = blank_i + di, blank_j + dj
                if 0 <= ni < self.SIZE and 0 <= nj < self.SIZE:
                    # Create new state by swapping blank with neighbor
                    new_state = list(list(row) for row in current_state)
                    new_state[blank_i][blank_j], new_state[ni][nj] = new_state[ni][nj], new_state[blank_i][blank_j]
                    new_state_tuple = tuple(tuple(row) for row in new_state)

                    if new_state_tuple not in visited:
                        visited.add(new_state_tuple)
                        queue.append((new_state_tuple, path + [direction]))

        return []  # No solution found
```