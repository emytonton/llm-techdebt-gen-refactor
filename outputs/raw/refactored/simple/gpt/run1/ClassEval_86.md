```python
from typing import List, Optional, Tuple


class TicTacToe:
    """
    Represents a game of Tic-Tac-Toe on an N x N board.
    Supports making moves, checking for a winner, and determining if the board is full.
    """

    PLAYER_X: str = 'X'
    PLAYER_O: str = 'O'
    EMPTY: str = ' '

    def __init__(self, N: int = 3) -> None:
        """
        Initialize an N x N game board with all empty spaces.
        The starting player is 'X'.

        :param N: Dimension of the board (default 3).
        """
        if N < 1:
            raise ValueError("Board dimension N must be at least 1")
        self.N: int = N
        self.board: List[List[str]] = [[self.EMPTY for _ in range(N)] for _ in range(N)]
        self.current_player: str = self.PLAYER_X

    def make_move(self, row: int, col: int) -> bool:
        """
        Place the current player's mark at the specified position and switch players.

        :param row: Row index of the move.
        :param col: Column index of the move.
        :return: True if the move was legal and made, False otherwise.
        """
        if not self._is_valid_move(row, col):
            return False

        self.board[row][col] = self.current_player
        self.current_player = self._next_player(self.current_player)
        return True

    def check_winner(self) -> Optional[str]:
        """
        Check all rows, columns, and both diagonals for a winning line.

        :return: The winning player's mark ('X' or 'O'), or None if no winner yet.
        """
        for line in self._all_winning_lines():
            winner = self._check_line(line)
            if winner:
                return winner
        return None

    def is_board_full(self) -> bool:
        """
        Determine whether every cell on the board is occupied.

        :return: True if the board has no empty cells, False otherwise.
        """
        return all(cell != self.EMPTY for row in self.board for cell in row)

    # --------------------------------------------------------------------- #
    # Private helper methods
    # --------------------------------------------------------------------- #
    def _is_valid_move(self, row: int, col: int) -> bool:
        """Return True if (row, col) is inside the board and the cell is empty."""
        return (
            0 <= row < self.N
            and 0 <= col < self.N
            and self.board[row][col] == self.EMPTY
        )

    @staticmethod
    def _next_player(current: str) -> str:
        """Alternate between 'X' and 'O'."""
        return TicTacToe.PLAYER_O if current == TicTacToe.PLAYER_X else TicTacToe.PLAYER_X

    def _all_winning_lines(self) -> List[List[Tuple[int, int]]]:
        """
        Generate all lines (rows, columns, diagonals) that constitute a win.
        Each line is a list of (row, col) coordinates.
        """
        lines: List[List[Tuple[int, int]]] = []

        # Rows
        for r in range(self.N):
            lines.append([(r, c) for c in range(self.N)])

        # Columns
        for c in range(self.N):
            lines.append([(r, c) for r in range(self.N)])

        # Main diagonal
        lines.append([(i, i) for i in range(self.N)])

        # Anti-diagonal
        lines.append([(i, self.N - 1 - i) for i in range(self.N)])

        return lines

    def _check_line(self, line: List[Tuple[int, int]]) -> Optional[str]:
        """
        Check a single line for a winner.

        :param line: List of (row, col) coordinates.
        :return: The player mark if the line is a winning line, else None.
        """
        first_row, first_col = line[0]
        first_mark = self.board[first_row][first_col]
        if first_mark == self.EMPTY:
            return None

        if all(self.board[r][c] == first_mark for r, c in line):
            return first_mark
        return None
```