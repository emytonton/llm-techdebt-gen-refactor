import random
import collections

class MahjongConnect:
    """
    MahjongConnect is a class representing a game board for Mahjong Connect with features like 
    creating the board, checking valid moves, finding paths, removing icons, and checking if the game is over.
    """

    def __init__(self, BOARD_SIZE, ICONS):
        """
        initialize the board size and the icon list, create the game board
        :param BOARD_SIZE: list of two integer numbers, representing the number of rows and columns of the game board
        :param ICONS: list of string, representing the icons
        """
        self.BOARD_SIZE = BOARD_SIZE
        self.ICONS = ICONS
        self.board = self.create_board()

    def create_board(self):
        """
        create the game board with the given board size and icons
        :return: 2-dimensional list, the game board
        """
        rows, cols = self.BOARD_SIZE
        return [[random.choice(self.ICONS) for _ in range(cols)] for _ in range(rows)]

    def is_valid_move(self, pos1, pos2):
        """
        check if the move of two icons is valid (i.e. positions are within the game board range, 
        the two positions are not the same, the two positions have the same icon, 
        and there is a valid path between the two positions)
        :param pos1: position tuple(x, y) of the first icon
        :param pos2: position tuple(x, y) of the second icon
        :return: True or False, representing whether the move of two icons is valid
        """
        r1, c1 = pos1
        r2, c2 = pos2
        rows, cols = self.BOARD_SIZE

        # Check if positions are within the game board range
        if not (0 <= r1 < rows and 0 <= c1 < cols and 0 <= r2 < rows and 0 <= c2 < cols):
            return False

        # Check if the two positions are not the same
        if pos1 == pos2:
            return False

        # Check if the two positions have the same icon and are not empty
        if self.board[r1][c1] == ' ' or self.board[r1][c1] != self.board[r2][c2]:
            return False

        # Check if there is a valid path between the two positions
        return self.has_path(pos1, pos2)

    def has_path(self, pos1, pos2):
        """
        check if there is a path between two icons (max 2 turns)
        :param pos1: position tuple(x, y) of the first icon
        :param pos2: position tuple(x, y) of the second icon
        :return: True or False, representing whether there is a path between two icons
        """
        rows, cols = self.BOARD_SIZE
        start_r, start_c = pos1
        end_r, end_c = pos2
        
        # directions: 0: North, 1: East, 2: South, 3: West
        directions = [(-1, 0), (0, 1), (1, 0), (0, -1)]
        queue = collections.deque()
        
        # Initial: from start, we can move in any of the 4 directions
        for d in range(4):
            queue.append((start_r, start_c, d, 0))
        
        # visited stores (row, col, direction) -> minimum turns to reach this state
        visited = {}
        
        while queue:
            r, c, d, turns = queue.popleft()
            
            dr, dc = directions[d]
            nr, nc = r + dr, c + dc
            
            if 0 <= nr < rows and 0 <= nc < cols:
                # If we reached the target icon
                if (nr, nc) == (end_r, end_c):
                    return True
                
                # We can only pass through empty cells
                if self.board[nr][nc] == ' ':
                    # Option 1: Continue moving straight (no turn added)
                    if (nr, nc, d) not in visited or visited[(nr, nc, d)] > turns:
                        visited[(nr, nc, d)] = turns
                        queue.append((nr, nc, d, turns))
                    
                    # Option 2: Turn at the current empty cell (1 turn added)
                    if turns < 2:
                        for nd in range(4):
                            if nd != d:
                                if (nr, nc, nd) not in visited or visited[(nr, nc, nd)] > turns + 1:
                                    visited[(nr, nc, nd)] = turns + 1
                                    queue.append((nr, nc, nd, turns + 1))
                                    
        return False

    def remove_icons(self, pos1, pos2):
        """
        remove the connected icons on the game board
        :param pos1: position tuple(x, y) of the first icon to be removed
        :param pos2: position tuple(x, y) of the second icon to be removed
        :return: None
        """
        self.board[pos1[0]][pos1[1]] = ' '
        self.board[pos2[0]][pos2[1]] = ' '

    def is_game_over(self):
        """
        Check if the game is over (i.e., if there are no more icons on the game board)
        :return: True or False, representing whether the game is over
        """
        return all(cell == ' ' for row in self.board for cell in row)
