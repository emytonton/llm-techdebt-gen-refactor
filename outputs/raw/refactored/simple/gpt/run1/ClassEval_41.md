```python
from typing import List, Tuple, Optional

class GomokuGame:
    """
    Implementation of a Gomoku game supporting move making, winner checking,
    and five-in-a-row detection on a square board.
    """

    EMPTY = ' '
    PLAYER_X = 'X'
    PLAYER_O = 'O'
    WIN_LENGTH = 5
    DIRECTIONS = [
        (0, 1),   # horizontal
        (1, 0),   # vertical
        (1, 1),   # diagonal down-right
        (1, -1)   # diagonal down-left
    ]

    def __init__(self, board_size: int) -> None:
        """
        Initialize the game with a given board size.
        The board is filled with empty spaces and the starting player is 'X'.

        :param board_size: The size of the square board (board_size x board_size).
        """
        self.board_size = board_size
        self.board: List[List[str]] = [
            [self.EMPTY for _ in range(board_size)] for _ in range(board_size)
        ]
        self.current_player = self.PLAYER_X

    def make_move(self, row: int, col: int) -> bool:
        """
        Attempt to place the current player's symbol at the given position.

        :param row: Row index of the move.
        :param col: Column index of the move.
        :return: True if the move was valid and made, False otherwise.
        """
        if not self._is_valid_move(row, col):
            return False

        self.board[row][col] = self.current_player
        self._switch_player()
        return True

    def check_winner(self) -> Optional[str]:
        """
        Check the entire board for a winning five-in-a-row.

        :return: The winning player's symbol ('X' or 'O') if there is a winner,
                 otherwise None.
        """
        for row in range(self.board_size):
            for col in range(self.board_size):
                if self.board[row][col] != self.EMPTY:
                    for direction in self.DIRECTIONS:
                        if self._check_five_in_a_row(row, col, direction):
                            return self.board[row][col]
        return None

    def _is_valid_move(self, row: int, col: int) -> bool:
        """Check if the move is within bounds and the cell is empty."""
        return (
            0 <= row < self.board_size
            and 0 <= col < self.board_size
            and self.board[row][col] == self.EMPTY
        )

    def _switch_player(self) -> None:
        """Alternate the current player between 'X' and 'O'."""
        self.current_player = (
            self.PLAYER_O if self.current_player == self.PLAYER_X else self.PLAYER_X
        )

    def _check_five_in_a_row(
        self, row: int, col: int, direction: Tuple[int, int]
    ) -> bool:
        """
        Check if there are WIN_LENGTH consecutive symbols of the same player
        starting from (row, col) in the given direction.

        :param row: Starting row index.
        :param col: Starting column index.
        :param direction: A (dx, dy) tuple representing the direction to check.
        :return: True if five in a row found, False otherwise.
        """
        dx, dy = direction
        symbol = self.board[row][col]

        for i in range(1, self.WIN_LENGTH):
            new_row = row + i * dx
            new_col = col + i * dy

            if not (0 <= new_row < self.board_size and 0 <= new_col < self.board_size):
                return False
            if self.board[new_row][new_col] != symbol:
                return False

        return True
```