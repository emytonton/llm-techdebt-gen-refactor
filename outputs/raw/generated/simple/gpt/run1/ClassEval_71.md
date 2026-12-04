```python
class PushBoxGame:
    """
    This class implements a functionality of a sokoban game, where the player needs to move boxes to designated targets in order to win.
    """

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
                if ch == 'O':
                    self.player_row = r
                    self.player_col = c
                    base_row.append(' ')
                elif ch == 'X':
                    self.boxes.append((r, c))
                    base_row.append(' ')
                elif ch == 'G':
                    self.targets.append((r, c))
                    base_row.append('G')
                elif ch == '#':
                    base_row.append('#')
                else:
                    base_row.append(' ')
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
        for box in self.boxes:
            if box not in self.targets:
                self.is_game_over = False
                return False
        self.is_game_over = True
        return True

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
        dr, dc = 0, 0
        if direction == 'w':
            dr = -1
        elif direction == 's':
            dr = 1
        elif direction == 'a':
            dc = -1
        elif direction == 'd':
            dc = 1
        else:
            return False

        new_r = self.player_row + dr
        new_c = self.player_col + dc

        # Check bounds
        if not (0 <= new_r < len(self.base_map) and 0 <= new_c < len(self.base_map[0])):
            return False

        # Check wall
        if self.base_map[new_r][new_c] == '#':
            return False

        # Check if there is a box at the new position
        if (new_r, new_c) in self.boxes:
            box_new_r = new_r + dr
            box_new_c = new_c + dc
            # Check bounds for box
            if not (0 <= box_new_r < len(self.base_map) and 0 <= box_new_c < len(self.base_map[0])):
                return False
            # Check wall or another box
            if self.base_map[box_new_r][box_new_c] == '#' or (box_new_r, box_new_c) in self.boxes:
                return False
            # Move the box
            for i, box in enumerate(self.boxes):
                if box == (new_r, new_c):
                    self.boxes[i] = (box_new_r, box_new_c)
                    break
            # Move player
            self.player_row = new_r
            self.player_col = new_c
        else:
            # Move player
            self.player_row = new_r
            self.player_col = new_c

        return self.check_win()

    def print_map(self):
        """
        Print the current game map with the player, boxes, targets, and walls.
        """
        display_map = [row[:] for row in self.base_map]
        for (r, c) in self.boxes:
            display_map[r][c] = 'X'
        display_map[self.player_row][self.player_col] = 'O'
        for row in display_map:
            print(' '.join(row))
```