```python
import random
from collections import deque
from typing import List, Tuple, Union

class MinesweeperGame:
    """
    This is a class that implements mine sweeping games including minesweeping and winning judgment.
    """
    # Directions for the 8 neighboring cells (class constant)
    DIRECTIONS: List[Tuple[int, int]] = [
        (-1, -1), (-1, 0), (-1, 1),
        (0, -1),           (0, 1),
        (1, -1),  (1, 0),  (1, 1)
    ]

    def __init__(self, n: int, k: int) -> None:
        """
        Initializes the MinesweeperGame class with the size of the board and the number of mines.
        :param n: The size of the board, int.
        :param k: The number of mines, int.
        """
        self.n = n
        self.k = k
        self.minesweeper_map = self.generate_mine_sweeper_map()
        self.player_map = self.generate_player_map()
        self.score = 0

    def generate_mine_sweeper_map(self) -> List[List[Union[str, int]]]:
        """
        Generates a minesweeper map with the given size of the board and the number of mines.
        :return: The minesweeper map, list.
        >>> minesweeper_game = MinesweeperGame(3, 1)
        >>> minesweeper_game.generate_mine_sweeper_map()  # doctest: +SKIP
        [['X', 1, 0], [1, 1, 0], [0, 0, 0]]
        """
        # Create an n x n grid initialized with 0
        mine_map = [[0 for _ in range(self.n)] for _ in range(self.n)]
        
        # Randomly select k distinct positions for mines
        total_cells = self.n * self.n
        mine_indices = random.sample(range(total_cells), self.k)
        
        # Place mines
        for idx in mine_indices:
            i, j = divmod(idx, self.n)
            mine_map[i][j] = 'X'
        
        # Increment counters around each mine
        for idx in mine_indices:
            i, j = divmod(idx, self.n)
            for dx, dy in self.DIRECTIONS:
                ni, nj = i + dx, j + dy
                if 0 <= ni < self.n and 0 <= nj < self.n and mine_map[ni][nj] != 'X':
                    mine_map[ni][nj] += 1
                    
        return mine_map

    def generate_player_map(self) -> List[List[str]]:
        """
        Generates a player map with the given size of the board.
        :return: The player map, list.
        >>> minesweeper_game = MinesweeperGame(3, 1)
        >>> minesweeper_game.generate_player_map()
        [['-', '-', '-'], ['-', '-', '-'], ['-', '-', '-']]
        """
        return [['-' for _ in range(self.n)] for _ in range(self.n)]

    def check_won(self, player_map: List[List[str]]) -> bool:
        """
        Checks whether the player has won the game.
        :param player_map: The player map to check.
        :return: True if the player has won the game, False otherwise.
        >>> minesweeper_game = MinesweeperGame(3, 1)
        >>> minesweeper_game.minesweeper_map = [['X', 1, 0], [1, 1, 0], [0, 0, 0]]
        >>> minesweeper_game.player_map = [['-', '-', '-'], ['-', '-', '-'], ['-', '-', '-']]
        >>> minesweeper_game.check_won(minesweeper_game.player_map)
        False
        """
        for i in range(self.n):
            for j in range(self.n):
                # If the cell is not a mine in the real map but is still hidden ('-') in the player map, the game is not won.
                if self.minesweeper_map[i][j] != 'X' and player_map[i][j] == '-':
                    return False
        return True

    def _flood_fill(self, start_x: int, start_y: int) -> None:
        """
        Performs flood fill (BFS) to reveal all connected zero cells and their numbered neighbors.
        :param start_x: Starting row coordinate.
        :param start_y: Starting column coordinate.
        """
        queue = deque([(start_x, start_y)])
        visited = set([(start_x, start_y)])
        
        while queue:
            cx, cy = queue.popleft()
            for dx, dy in self.DIRECTIONS:
                nx, ny = cx + dx, cy + dy
                if 0 <= nx < self.n and 0 <= ny < self.n:
                    # Only process hidden non-mine cells
                    if self.minesweeper_map[nx][ny] != 'X' and self.player_map[nx][ny] == '-':
                        self.player_map[nx][ny] = self.minesweeper_map[nx][ny]
                        # If the newly revealed cell is also 0, add it to the queue for further expansion
                        if self.minesweeper_map[nx][ny] == 0 and (nx, ny) not in visited:
                            visited.add((nx, ny))
                            queue.append((nx, ny))

    def sweep(self, x: int, y: int) -> Union[bool, List[List[str]]]:
        """
        Sweeps the given position.
        :param x: The x coordinate of the position (row), int.
        :param y: The y coordinate of the position (column), int.
        :return: True if the player has won the game, False otherwise (hit a mine),
                 if the game still continues, return the player map, list.
        >>> minesweeper_game = MinesweeperGame(3, 1)
        >>> minesweeper_game.minesweeper_map = [['X', 1, 0], [1, 1, 0], [0, 0, 0]]
        >>> minesweeper_game.player_map = [['-', '-', '-'], ['-', '-', '-'], ['-', '-', '-']]
        >>> minesweeper_game.sweep(1, 1)
        [['-', '-', '-'], ['-', 1, '-'], ['-', '-', '-']]
        """
        # Check bounds
        if not (0 <= x < self.n and 0 <= y < self.n):
            return self.player_map

        # If the cell is already revealed, do nothing and return the current map
        if self.player_map[x][y] != '-':
            return self.player_map

        # If the cell contains a mine, the player loses
        if self.minesweeper_map[x][y] == 'X':
            return False

        # Reveal the cell
        self.player_map[x][y] = self.minesweeper_map[x][y]

        # If the revealed cell is 0, perform a flood fill to reveal adjacent cells
        if self.minesweeper_map[x][y] == 0:
            self._flood_fill(x, y)

        # After revealing, check if the player has won
        if self.check_won(self.player_map):
            return True

        # Game continues
        return self.player_map
```