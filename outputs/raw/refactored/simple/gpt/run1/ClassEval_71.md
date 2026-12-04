```python
class PushBoxGame:
    """
    This class implements a functionality of a sokoban game, where the player needs to move boxes to designated targets in order to win.
    """

    # Constants for map elements
    WALL = '#'
    PLAYER = 'O'
    TARGET = 'G'
    BOX = 'X'
    EMPTY = ' '

    # Direction vectors: (delta_row, delta_col)
    DIRECTIONS = {
        'w': (-1, 0),  # up
        's': (1, 0),   # down
        'a': (0, -1),  # left
        'd': (0, 1)    # right
    }

    def __init__(self, map):
        """
        Initialize the push box game with the map and various attributes.
        :param map: list[str], the map of the push box game, represented as a list of strings. 
            Each character on the map represents a different element, including the following:
            - '#' represents a wall that neither the player nor the box can pass through;
            - 'O' represents the initial position of the player;
            - 'G' represents the target position;
            - 'X' represents the initial position of the box.
        >>> map = ["#####", "#O  #", "# X #", "#  G#", "#####"]   
        >>> game = PushBoxGame(map)                
        """
        self.map = map
        self.player_row = 0
        self.player_col = 0
        self.targets = []
        self.boxes = []
        self.target_count = 0
        self.is_game_over = False
        self.base_map = []  # static elements: walls, targets, empty spaces
        self.init_game()

    def init_game(self):
        """
        Initialize the game by setting the positions of the player, targets, and boxes based on the map.
        >>> game = PushBoxGame(["#####", "#O  #", "# X #", "#  G#", "#####"]) 
        >>> game.targets
        [(3, 3)]
        >>> game.boxes
        [(2, 2)]
        >>> game.player_row
        1
        >>> game.player_col
        1
        """
        self.base_map = []
        self.targets = []
        self.boxes = []
        for r, row in enumerate(self.map):
            base_row = []
            for c, ch in enumerate(row):
                if ch == self.PLAYER:
                    self.player_row = r
                    self.player_col = c
                    base_row.append(self.EMPTY)
                elif ch == self.BOX:
                    self.boxes.append((r, c))
                    base_row.append(self.EMPTY)
                elif ch == self.TARGET:
                    self.targets.append((r, c))
                    base_row.append(self.TARGET)
                elif ch == self.WALL:
                    base_row.append(self.WALL)
                else:
                    base_row.append(self.EMPTY)
            self.base_map.append(base_row)
        self.target_count = len(self.targets)
        self.is_game_over = False

    def check_win(self):
        """
        Check if the game is won. The game is won when all the boxes are placed on target positions.
        And update the value of self.is_game_over.
        :return self.is_game_over: True if all the boxes are placed on target positions, or False otherwise.
        >>> game = PushBoxGame(["#####", "#O  #", "# X #", "#  G#", "#####"]) 
        >>> game.check_win()
        """
        # Since number of boxes equals number of targets, we can compare sets
        self.is_game_over = set(self.boxes) == set(self.targets)
        return self.is_game_over

    def move(self, direction):
        """
        Move the player based on the specified direction and check if the game is won.
        :param direction: str, the direction of the player's movement. 
            It can be 'w', 's', 'a', or 'd' representing up, down, left, or right respectively.

        :return: True if the game is won, False otherwise.
        >>> game = PushBoxGame(["#####", "#O  #", "# X #", "#  G#", "#####"])       
        >>> game.print_map()
        # # # # # 
        # O     #
        #   X   #
        #     G #
        # # # # #
        >>> game.move('d')
        False
        >>> game.move('s')   
        False
        >>> game.move('a')   
        False
        >>> game.move('s') 
        False
        >>> game.move('d') 
        True
        """
        # Get direction vector
        dr, dc = self.DIRECTIONS.get(direction, (0, 0))
        if (dr, dc) == (0, 0):
            return False

        new_r = self.player_row + dr
        new_c = self.player_col + dc

        # Check if new player position is valid
        if not self._is_valid_position(new_r, new_c):
            return False

        # Check if there's a box at the new position
        if (new_r, new_c) in self.boxes:
            box_new_r = new_r + dr
            box_new_c = new_c + dc
            # Check if box can be moved
            if not self._is_valid_position(box_new_r, box_new_c) or (box_new_r, box_new_c) in self.boxes:
                return False
            # Move the box
            self._move_box((new_r, new_c), (box_new_r, box_new_c))

        # Move player
        self.player_row = new_r
        self.player_col = new_c

        return self.check_win()

    def _is_valid_position(self, row, col):
        """Check if position is within bounds and not a wall."""
        if not (0 <= row < len(self.base_map) and 0 <= col < len(self.base_map[0])):
            return False
        return self.base_map[row][col] != self.WALL

    def _move_box(self, from_pos, to_pos):
        """Move a box from from_pos to to_pos."""
        for i, box in enumerate(self.boxes):
            if box == from_pos:
                self.boxes[i] = to_pos
                break

    def print_map(self):
        """
        Print the current game map with the player, boxes, targets, and walls.
        """
        display_map = [row[:] for row in self.base_map]
        for (r, c) in self.boxes:
            display_map[r][c] = self.BOX
        display_map[self.player_row][self.player_col] = self.PLAYER
        for row in display_map:
            print(' '.join(row))