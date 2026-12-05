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

    def generate_mine_sweeper_map(self):
        """
        Generates a minesweeper map with the given size of the board and the number of mines,
        the given parameter n is the size of the board, the size of the board is n*n,
        the parameter k is the number of mines, 'X' represents the mine,
        other numbers represent the number of mines around the position.
        :return: The minesweeper map, list.
        """
        # Initialize the board with 0s
        board = [[0 for _ in range(self.n)] for _ in range(self.n)]
        
        # Randomly place k mines on the board
        all_positions = [(r, c) for r in range(self.n) for c in range(self.n)]
        mine_positions = random.sample(all_positions, self.k)
        for r, c in mine_positions:
            board[r][c] = 'X'
        
        # Calculate the number of mines surrounding each non-mine cell
        for r in range(self.n):
            for c in range(self.n):
                if board[r][c] == 'X':
                    continue
                
                mine_count = 0
                for dr in [-1, 0, 1]:
                    for dc in [-1, 0, 1]:
                        if dr == 0 and dc == 0:
                            continue
                        nr, nc = r + dr, c + dc
                        if 0 <= nr < self.n and 0 <= nc < self.n:
                            if board[nr][nc] == 'X':
                                mine_count += 1
                board[r][c] = mine_count
        
        return board

    def generate_playerMap(self):
        """
        Generates a player map with the given size of the board, the given parameter n is the size of the board,
        the size of the board is n*n, the parameter k is the number of mines, '-' represents the unknown position.
        :return: The player map, list.
        """
        return [['-' for _ in range(self.n)] for _ in range(self.n)]

    def check_won(self, map):
        """
        Checks whether the player has won the game. The player wins if all non-mine cells 
        have been revealed in the player map.
        :return: True if the player has won the game, False otherwise.
        """
        for r in range(self.n):
            for c in range(self.n):
                # If a cell is not a mine but is still hidden ('-'), the player hasn't won yet
                if self.minesweeper_map[r][c] != 'X' and map[r][c] == '-':
                    return False
        return True

    def sweep(self, x, y):
        """
        Sweeps the given position.
        :param x: The x coordinate of the position, int.
        :param y: The y coordinate of the position, int.
        :return: True if the player has won the game, False if the player hits a mine, 
                 otherwise return the player map if the game still continues.
        """
        # Reveal the cell by copying the value from the minesweeper map
        self.player_map[x][y] = self.minesweeper_map[x][y]
        
        # If the revealed cell is a mine, the player loses immediately
        if self.minesweeper_map[x][y] == 'X':
            return False
        
        # Check if the player has revealed all non-mine cells
        if self.check_won(self.player_map):
            return True
        
        # If the game continues, return the current state of the player map
        return self.player_map
