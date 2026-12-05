import random

class MinesweeperGame:
    """
    This is a class that implements mine sweeping games including minesweeping and winning judgment.
    """

    def __init__(self, n, k) -> None:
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

    def _get_neighbors(self, r, c):
        """
        Helper method to get valid neighboring coordinates for a given cell.
        """
        for dr in [-1, 0, 1]:
            for dc in [-1, 0, 1]:
                if dr == 0 and dc == 0:
                    continue
                nr, nc = r + dr, c + dc
                if 0 <= nr < self.n and 0 <= nc < self.n:
                    yield nr, nc

    def generate_mine_sweeper_map(self):
        """
        Generates a minesweeper map with the given size of the board and the number of mines.
        'X' represents the mine, other numbers represent the number of mines around the position.
        :return: The minesweeper map, list.
        """
        # Initialize the map with zeros
        res = [[0 for _ in range(self.n)] for _ in range(self.n)]
        
        # Randomly place k mines
        all_positions = [(r, c) for r in range(self.n) for c in range(self.n)]
        mine_positions = random.sample(all_positions, self.k)
        for r, c in mine_positions:
            res[r][c] = 'X'
            
        # Calculate the number of mines around each non-mine cell
        for r in range(self.n):
            for c in range(self.n):
                if res[r][c] == 'X':
                    continue
                
                mine_count = sum(1 for nr, nc in self._get_neighbors(r, c) if res[nr][nc] == 'X')
                res[r][c] = mine_count
                
        return res

    def generate_playerMap(self):
        """
        Generates a player map with the given size of the board.
        '-' represents the unknown position.
        :return: The player map, list.
        """
        return [['-' for _ in range(self.n)] for _ in range(self.n)]

    def check_won(self, map):
        """
        Checks whether the player has won the game.
        The player wins if all non-mine cells have been revealed.
        :param map: The current player map.
        :return: True if the player has won the game, False otherwise.
        """
        return all(
            map[r][c] != '-' or self.minesweeper_map[r][c] == 'X'
            for r in range(self.n)
            for c in range(self.n)
        )

    def sweep(self, x, y):
        """
        Sweeps the given position.
        :param x: The x coordinate of the position, int.
        :param y: The y coordinate of the position, int.
        :return: True if the player has won, False if a mine is hit, 
                 otherwise returns the current player map.
        """
        # Reveal the cell at (x, y)
        cell_value = self.minesweeper_map[x][y]
        self.player_map[x][y] = cell_value
        
        # If the revealed cell is a mine, the player loses
        if cell_value == 'X':
            return False
        
        # Check if the player has won the game
        if self.check_won(self.player_map):
            return True
        
        # Otherwise, the game continues; return the current player map
        return self.player_map
