```python
import random
from collections import deque

class MahjongConnect:
    """
    MahjongConnect is a class representing a game board for Mahjong Connect with features like creating the board, checking valid moves, finding paths, removing icons, and checking if the game is over.
    """

    def __init__(self, BOARD_SIZE, ICONS):
        """
        initialize the board size and the icon list, create the game board
        :param BOARD_SIZE: list of two integer numbers, representing the number of rows and columns of the game board
        :param ICONS: list of string, representing the icons
        >>> mc = MahjongConnect([4, 4], ['a', 'b', 'c'])
        mc.BOARD_SIZE = [4, 4]
        mc.ICONS = ['a', 'b', 'c']
        mc.board = mc.create_board()
        """
        self.BOARD_SIZE = BOARD_SIZE
        self.ICONS = ICONS
        self.board = self.create_board()

    def create_board(self):
        """
        create the game board with the given board size and icons
        :return: 2-dimensional list, the game board
        >>> mc = MahjongConnect([4, 4], ['a', 'b', 'c'])
        >>> mc.create_board()
        mc.board = [['a', 'b', 'c', 'a'],
                    ['a', 'b', 'c', 'a'],
                    ['a', 'b', 'c', 'a'],
                    ['a', 'b', 'c', 'a']]
        """
        rows, cols = self.BOARD_SIZE
        board = []
        for i in range(rows):
            row = []
            for j in range(cols):
                row.append(self.ICONS[j % len(self.ICONS)])
            board.append(row)
        return board

    def is_valid_move(self, pos1, pos2):
        """
        check if the move of two icons is valid (i.e. positions are within the game board range, the two positions are not the same, the two positions have the same icon, and there is a valid path between the two positions)
        :param pos1: position tuple(x, y) of the first icon
        :param pos2: position tuple(x, y) of the second icon
        :return:True or False ,representing whether the move of two icons is valid
        >>> mc = MahjongConnect([4, 4], ['a', 'b', 'c'])
        mc.board = [['a', 'b', 'c', 'a'],
                    ['a', 'b', 'c', 'a'],
                    ['a', 'b', 'c', 'a'],
                    ['a', 'b', 'c', 'a']]
        >>> mc.is_valid_move((0, 0), (1, 0))
        True
        """
        rows, cols = self.BOARD_SIZE
        x1, y1 = pos1
        x2, y2 = pos2

        # Check if positions are within board
        if not (0 <= x1 < rows and 0 <= y1 < cols and 0 <= x2 < rows and 0 <= y2 < cols):
            return False
        # Check if positions are the same
        if pos1 == pos2:
            return False
        # Check if icons are the same and not empty
        if self.board[x1][y1] != self.board[x2][y2] or self.board[x1][y1] == ' ':
            return False
        # Check if there is a valid path
        return self.has_path(pos1, pos2)

    def has_path(self, pos1, pos2):
        """
        check if there is a path between two icons
        :param pos1: position tuple(x, y) of the first icon
        :param pos2: position tuple(x, y) of the second icon
        :return: True or False ,representing whether there is a path between two icons
        >>> mc = MahjongConnect([4, 4], ['a', 'b', 'c'])
        mc.board = [['a', 'b', 'c', 'a'],
                    ['a', 'b', 'c', 'a'],
                    ['a', 'b', 'c', 'a'],
                    ['a', 'b', 'c', 'a']]
        >>> mc.has_path((0, 0), (1, 0))
        True
        """
        rows, cols = self.BOARD_SIZE
        sx, sy = pos1
        tx, ty = pos2

        # If start or target out of bounds (should be caught by is_valid_move, but safe)
        if not (0 <= sx < rows and 0 <= sy < cols and 0 <= tx < rows and 0 <= ty < cols):
            return False
        # If icons don't match or are empty
        if self.board[sx][sy] != self.board[tx][ty] or self.board[sx][sy] == ' ':
            return False
        if pos1 == pos2:
            return False

        # Directions: up, right, down, left
        dirs = [(-1, 0), (0, 1), (1, 0), (0, -1)]
        INF = 10**9
        # visited[x][y][dir] = minimum turns used to reach (x,y) coming from direction dir
        visited = [[[INF] * 4 for _ in range(cols)] for _ in range(rows)]
        q = deque()

        # From start, try moving in all four directions
        for d in range(4):
            nx, ny = sx + dirs[d][0], sy + dirs[d][1]
            if 0 <= nx < rows and 0 <= ny < cols:
                # The next cell must be either empty or the target
                if (nx, ny) == (tx, ty) or self.board[nx][ny] == ' ':
                    visited[nx][ny][d] = 0
                    q.append((nx, ny, d, 0))

        while q:
            x, y, d, turns = q.popleft()
            if (x, y) == (tx, ty):
                return True

            # Continue straight
            nx, ny = x + dirs[d][0], y + dirs[d][1]
            if 0 <= nx < rows and 0 <= ny < cols:
                if (nx, ny) == (tx, ty) or self.board[nx][ny] == ' ':
                    if turns < visited[nx][ny][d]:
                        visited[nx][ny][d] = turns
                        q.append((nx, ny, d, turns))

            # Turn (if we have turns left)
            if turns < 2:
                for nd in range(4):
                    if nd == d:
                        continue
                    nx, ny = x + dirs[nd][0], y + dirs[nd][1]
                    if 0 <= nx < rows and 0 <= ny < cols:
                        if (nx, ny) == (tx, ty) or self.board[nx][ny] == ' ':
                            if turns + 1 < visited[nx][ny][nd]:
                                visited[nx][ny][nd] = turns + 1
                                q.append((nx, ny, nd, turns + 1))

        return False

    def remove_icons(self, pos1, pos2):
        """
        remove the connected icons on the game board
        :param pos1: position tuple(x, y) of the first icon to be removed
        :param pos2: position tuple(x, y) of the second icon to be removed
        :return: None
        >>> mc = MahjongConnect([4, 4], ['a', 'b', 'c'])
        mc.board = [['a', 'b', 'c', 'a'],
                    ['a', 'b', 'c', 'a'],
                    ['a', 'b', 'c', 'a'],
                    ['a', 'b', 'c', 'a']]
        >>> mc.remove_icons((0, 0), (1, 0))
        mc.board = [[' ', 'b', 'c', 'a'],
                    [' ', 'b', 'c', 'a'],
                    ['a', 'b', 'c', 'a'],
                    ['a', 'b', 'c', 'a']]
        """
        x1, y1 = pos1
        x2, y2 = pos2
        self.board[x1][y1] = ' '
        self.board[x2][y2] = ' '

    def is_game_over(self):
        """
        Check if the game is over (i.e., if there are no more icons on the game board)
        :return: True or False ,representing whether the game is over
        >>> mc = MahjongConnect([4, 4] ['a', 'b', 'c'])
        >>> mc.board = [[' ', ' ', ' ', ' '],
        >>>         [' ', ' ', ' ', ' '],
        >>>         [' ', ' ', ' ', ' '],
        >>>         [' ', ' ', ' ', ' ']]
        >>> mc.is_game_over()
        True
        """
        for row in self.board:
            for cell in row:
                if cell != ' ':
                    return False
        return True
```