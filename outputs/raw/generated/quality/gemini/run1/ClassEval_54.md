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
        >>>mc = MahjongConnect([4, 4], ['a', 'b', 'c'])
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
        total_cells = rows * cols
        
        # Fill icons to match total cells
        full_icons = (self.ICONS * ((total_cells // len(self.ICONS)) + 1))[:total_cells]
        random.shuffle(full_icons)
        
        board = []
        for r in range(rows):
            row = full_icons[r * cols:(r + 1) * cols]
            board.append(row)
        return board

    def _is_within_bounds(self, pos):
        r, c = pos
        return 0 <= r < self.BOARD_SIZE[0] and 0 <= c < self.BOARD_SIZE[1]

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
        if pos1 == pos2:
            return False
        if not self._is_within_bounds(pos1) or not self._is_within_bounds(pos2):
            return False
        
        icon1 = self.board[pos1[0]][pos1[1]]
        icon2 = self.board[pos2[0]][pos2[1]]
        
        if icon1 == ' ' or icon1 != icon2:
            return False
            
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
        >>> mc.is_valid_move((0, 0), (1, 0))
        True
        """
        rows, cols = self.BOARD_SIZE
        # BFS storing (r, c, turns, direction)
        # direction: 0: up, 1: down, 2: left, 3: right, -1: start
        queue = deque([(pos1[0], pos1[1], -1, -1)])
        # Track minimum turns to reach a state (r, c, direction)
        visited = {}

        while queue:
            r, c, turns, dir_idx = queue.popleft()

            if (r, c) == pos2:
                return True

            if turns > 2:
                continue

            directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
            for next_dir_idx, (dr, dc) in enumerate(directions):
                nr, nc = r + dr, c + dc

                # A path can pass through empty spaces or directly to the target pos2
                is_empty = (0 <= nr < rows and 0 <= nc < cols and self.board[nr][nc] == ' ')
                is_target = (nr, nc) == pos2

                if is_empty or is_target:
                    next_turns = turns if (dir_idx == next_dir_idx or dir_idx == -1) else turns + 1
                    
                    if next_turns <= 2:
                        state_key = (nr, nc, next_dir_idx)
                        if state_key not in visited or visited[state_key] > next_turns:
                            visited[state_key] = next_turns
                            queue.append((nr, nc, next_turns, next_dir_idx))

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
        self.board[pos1[0]][pos1[1]] = ' '
        self.board[pos2[0]][pos2[1]] = ' '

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