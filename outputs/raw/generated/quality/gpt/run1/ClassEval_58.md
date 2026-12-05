```python
import random
from typing import List, Union


class MinesweeperGame:
    """
    This is a class that implements mine sweeping games including minesweeping and winning judgment.
    """

    def __init__(self, n: int, k: int) -> None:
        """
        Initializes the MinesweeperGame class with the size of the board and the number of mines.
        :param n: The size of the board, int.
        :param k: The number of mines, int.
        """
        self.n = n
        self.k = k
        self.minesweeper_map = self.generate_mine_sweeper_map()
        self.player_map = self.generate_playerMap()
        self.score = 0

    def generate_mine_sweeper_map(self) -> List[List[Union[str, int]]]:
        """
        Generates a minesweeper map with the given size of the board and the number of mines.
        The given parameter n is the size of the board, the size of the board is n*n,
        the parameter k is the number of mines.
        'X' represents the mine, other numbers represent the number of mines around the position.
        :return: The minesweeper map, list.
        >>> minesweeper_game = MinesweeperGame(3, 1)
        >>> minesweeper_game.generate_mine_sweeper_map()  # doctest: +SKIP
        [['X', 1, 0], [1, 1, 0], [0, 0, 0]]
        """
        # Initialize empty board with zeros
        board = [[0 for _ in range(self.n)] for _ in range(self.n)]

        # Place mines randomly
        mine_positions = random.sample(range(self.n * self.n), self.k)
        for pos in mine_positions:
            row, col = divmod(pos, self.n)
            board[row][col] = 'X'

        # Calculate numbers for non-mine cells
        for i in range(self.n):
            for j in range(self.n):
                if board[i][j] == 'X':
                    continue
                count = 0
                for dx in (-1, 0, 1):
                    for dy in (-1, 0, 1):
                        if dx == 0 and dy == 0:
                            continue
                        ni, nj = i + dx, j + dy
                        if 0 <= ni < self.n and 0 <= nj < self.n and board[ni][nj] == 'X':
                            count += 1
                board[i][j] = count
        return board

    def generate_playerMap(self) -> List[List[str]]:
        """
        Generates a player map with the given size of the board.
        The given parameter n is the size of the board, the size of the board is n*n.
        '-' represents the unknown position.
        :return: The player map, list.
        >>> minesweeper_game = MinesweeperGame(3, 1)
        >>> minesweeper_game.generate_playerMap()
        [['-', '-', '-'], ['-', '-', '-'], ['-', '-', '-']]
        """
        return [['-' for _ in range(self.n)] for _ in range(self.n)]

    def check_won(self, player_map: List[List[str]]) -> bool:
        """
        Checks whether the player has won the game.
        If there are only mines left unrevealed in the player map, return True, otherwise return False.
        :param player_map: The current player map.
        :return: True if the player has won the game, False otherwise.
        >>> minesweeper_game = MinesweeperGame(3, 1)
        >>> minesweeper_game.minesweeper_map = [['X', 1, 0], [1, 1, 0], [0, 0, 0]]
        >>> minesweeper_game.player_map = [['-', '-', '-'], ['-', '-', '-'], ['-', '-', '-']]
        >>> minesweeper_game.check_won(minesweeper_game.player_map)
        False
        """
        for i in range(self.n):
            for j in range(self.n):
                # If it's not a mine but still unrevealed, player hasn't won
                if self.minesweeper_map[i][j] != 'X' and player_map[i][j] == '-':
                    return False
        return True

    def sweep(self, x: int, y: int) -> Union[bool, List[List[str]]]:
        """
        Sweeps the given position.
        :param x: The x coordinate of the position, int.
        :param y: The y coordinate of the position, int.
        :return: True if the player has won the game, False if the player hit a mine,
                 otherwise the updated player map if the game continues.
        >>> minesweeper_game = MinesweeperGame(3, 1)
        >>> minesweeper_game.minesweeper_map = [['X', 1, 0], [1, 1, 0], [0, 0, 0]]
        >>> minesweeper_game.player_map = [['-', '-', '-'], ['-', '-', '-'], ['-', '-', '-']]
        >>> minesweeper_game.sweep(1, 1)
        [['-', '-', '-'], ['-', 1, '-'], ['-', '-', '-']]
        """
        # Check bounds
        if not (0 <= x < self.n and 0 <= y < self.n):
            return self.player_map

        # If already revealed, do nothing
        if self.player_map[x][y] != '-':
            return self.player_map

        # Hit a mine
        if self.minesweeper_map[x][y] == 'X':
            return False

        # Reveal the cell and possibly its neighbors
        self._reveal(x, y)

        # Check win condition
        if self.check_won(self.player_map):
            return True

        return self.player_map

    def _reveal(self, x: int, y: int) -> None:
        """
        Recursively reveals cells starting from (x, y).
        If the cell is a zero, reveals all adjacent unrevealed non-mine cells.
        """
        # If out of bounds or already revealed, stop
        if not (0 <= x < self.n and 0 <= y < self.n) or self.player_map[x][y] != '-':
            return

        cell_value = self.minesweeper_map[x][y]
        self.player_map[x][y] = cell_value

        # If it's a zero, reveal neighbors
        if cell_value == 0:
            for dx in (-1, 0, 1):
                for dy in (-1, 0, 1):
                    if dx == 0 and dy == 0:
                        continue
                    self._reveal(x + dx, y + dy)
```