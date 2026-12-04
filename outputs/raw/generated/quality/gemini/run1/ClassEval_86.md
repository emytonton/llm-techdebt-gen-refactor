```python
class TicTacToe:
    """
    The class represents a game of Tic-Tac-Toe and its functions include making a move on the board, checking for a winner, and determining if the board is full.
    """

    def __init__(self, N=3):
        """
        Initialize an NxN game board with all empty spaces and current symbol player, default is 'X'.
        """
        self.n = N
        self.board = [[' ' for _ in range(N)] for _ in range(N)]
        self.current_player = 'X'

    def make_move(self, row, col):
        """
        Place the current player's mark at the specified position on the board and switch the mark.
        :param row: int, the row index of the position
        :param col: int, the column index of the position
        :return: bool, indicating whether the move was successful or not
        >>> ttt.current_player
        'X'
        >>> ttt.make_move(1, 1)
        >>> ttt.current_player
        'O'
        """
        if not (0 <= row < self.n and 0 <= col < self.n):
            return False

        if self.board[row][col] != ' ':
            return False

        self.board[row][col] = self.current_player
        self.current_player = 'O' if self.current_player == 'X' else 'X'
        return True

    def check_winner(self):
        """
        Check if there is a winner on the board in rows, columns and diagonals three directions
        :return: str or None, the mark of the winner ('X' or 'O'), or None if there is no winner yet
        >>> moves = [(1, 0), (2, 0), (1, 1), (2, 1), (1, 2)]
        >>> for move in moves:
        ...     ttt.make_move(move[0], move[1])
        >>> ttt.check_winner()
        'X'
        """
        n = self.n

        # Check rows
        for row in self.board:
            if row[0] != ' ' and all(cell == row[0] for cell in row):
                return row[0]

        # Check columns
        for col in range(n):
            first_cell = self.board[0][col]
            if first_cell != ' ' and all(self.board[row][col] == first_cell for row in range(n)):
                return first_cell

        # Check main diagonal
        main_diag_first = self.board[0][0]
        if main_diag_first != ' ' and all(self.board[i][i] == main_diag_first for i in range(n)):
            return main_diag_first

        # Check anti-diagonal
        anti_diag_first = self.board[0][n - 1]
        if anti_diag_first != ' ' and all(self.board[i][n - 1 - i] == anti_diag_first for i in range(n)):
            return anti_diag_first

        return None

    def is_board_full(self):
        """
        Check if the game board is completely filled.
        :return: bool, indicating whether the game board is full or not
        >>> ttt.is_board_full()
        False
        """
        return all(cell != ' ' for row in self.board for cell in row)
```