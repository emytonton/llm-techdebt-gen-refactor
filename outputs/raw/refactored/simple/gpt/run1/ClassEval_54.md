```python
import random
from collections import deque
from typing import List, Tuple, Deque

class MahjongConnect:
    """
    MahjongConnect is a class representing a game board for Mahjong Connect with features like creating the board, checking valid moves, finding paths, removing icons, and checking if the game is over.
    """

    def __init__(self, BOARD_SIZE: List[int], ICONS: List[str]):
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

    def create_board(self) -> List[List[str]]:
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
        icon_cycle = self.ICONS * (cols // len(self.ICONS) + 1)
        return [icon_cycle[:cols] for _ in range(rows)]

    def _is_within_board(self, x: int, y: int) -> bool:
        """Check if coordinates are within board boundaries."""
        rows, cols = self.BOARD_SIZE
        return 0 <= x < rows and 0 <= y < cols

    def _is_empty(self, x: int, y: int) -> bool:
        """Check if cell is empty."""
        return self.board[x][y] == ' '

    def _icons_match(self, pos1: Tuple[int, int], pos2: Tuple[int, int]) -> bool:
        """Check if two positions have the same non-empty icon."""
        x1, y1 = pos1
        x2, y2 = pos2
        return (not self._is_empty(x1, y1) and 
                self.board[x1][y1] == self.board[x2][y2])

    def is_valid_move(self, pos1: Tuple[int, int], pos2: Tuple[int, int]) -> bool:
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
        if pos1 == pos2:
            return False
            
        x1, y1 = pos1
        x2, y2 = pos2
        
        if not (self._is_within_board(x1, y1) and self._is_within_board(x2, y2)):
            return False
            
        if not self._icons_match(pos1, pos2):
            return False
            
        return self.has_path(pos1, pos2)

    def has_path(self, pos1: Tuple[int, int], pos2: Tuple[int, int]) -> bool:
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

        if not (self._is_within_board(sx, sy) and self._is_within_board(tx, ty)):
            return False
        if not self._icons_match(pos1, pos2):
            return False
        if pos1 == pos2:
            return False

        # Directions: up, right, down, left
        dirs = [(-1, 0), (0, 1), (1, 0), (0, -1)]
        INF = 10**9
        # visited[x][y][dir] = minimum turns used to reach (x,y) coming from direction dir
        visited = [[[INF] * 4 for _ in range(cols)] for _ in range(rows)]
        q: Deque[Tuple[int, int, int, int]] = deque()

        # From start, try moving in all four directions
        for d in range(4):
            nx, ny = sx + dirs[d][0], sy + dirs[d][1]
            if self._is_within_board(nx, ny):
                if (nx, ny) == (tx, ty) or self._is_empty(nx, ny):
                    visited[nx][ny][d] = 0
                    q.append((nx, ny, d, 0))

        while q:
            x, y, d, turns = q.popleft()
            if (x, y) == (tx, ty):
                return True

            # Continue straight
            nx, ny = x + dirs[d][0], y + dirs[d][1]
            if self._is_within_board(nx, ny):
                if (nx, ny) == (tx, ty) or self._is_empty(nx, ny):
                    if turns < visited[nx][ny][d]:
                        visited[nx][ny][d] = turns
                        q.append((nx, ny, d, turns))

            # Turn (if we have turns left)
            if turns < 2:
                for nd in range(4):
                    if nd == d:
                        continue
                    nx, ny = x + dirs[nd][0], y + dirs[nd][1]
                    if self._is_within_board(nx, ny):
                        if (nx, ny) == (tx, ty) or self._is_empty(nx, ny):
                            if turns + 1 < visited[nx][ny][nd]:
                                visited[nx][ny][nd] = turns + 1
                                q.append((nx, ny, nd, turns + 1))

        return False

    def remove_icons(self, pos1: Tuple[int, int], pos2: Tuple[int, int]) -> None:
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

    def is_game_over(self) -> bool:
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
        return all(cell == ' ' for row in self.board for cell in row)
```