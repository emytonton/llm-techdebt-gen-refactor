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
        # Convert map to mutable list of lists of characters for easier manipulation
        self.map = [list(row) for row in map]
        self.player_row = 0
        self.player_col = 0
        self.targets = []
        self.boxes = []
        self.target_count = 0
        self.is_game_over = False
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
        self.targets = []
        self.boxes = []
        
        for r_idx, row in enumerate(self.map):
            for c_idx, cell in enumerate(row):
                if cell == 'O':
                    self.player_row = r_idx
                    self.player_col = c_idx
                    self.map[r_idx][c_idx] = ' '
                elif cell == 'X':
                    self.boxes.append((r_idx, c_idx))
                    self.map[r_idx][c_idx] = ' '
                elif cell == 'G':
                    self.targets.append((r_idx, c_idx))
                    self.map[r_idx][c_idx] = ' '
                elif cell == '*OG' or cell == 'OX':
                    # Handle any combined notations if necessary, standard Sokoban uses simple chars
                    pass
                    
        self.target_count = len(self.targets)

    def check_win(self):
        """
        Check if the game is won. The game is won when all the boxes are placed on target positions.
        And update the value of self.is_game_over.
        :return self.is_game_over: True if all the boxes are placed on target positions, or False otherwise.
        >>> game = PushBoxGame(["#####", "#O  #", "# X #", "#  G#", "#####"]) 
        >>> game.check_win()
        """
        if not self.boxes:
            self.is_game_over = False
            return self.is_game_over

        for box in self.boxes:
            if box not in self.targets:
                self.is_game_over = False
                return self.is_game_over

        self.is_game_over = True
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
        moves = {
            'w': (-1, 0),
            's': (1, 0),
            'a': (0, -1),
            'd': (0, 1)
        }

        if direction not in moves:
            return self.is_game_over

        dr, dc = moves[direction]
        next_r = self.player_row + dr
        next_c = self.player_col + dc

        # Check wall
        if self.map[next_r][next_c] == '#':
            return self.is_game_over

        # Check box
        if (next_r, next_c) in self.boxes:
            box_next_r = next_r + dr
            box_next_c = next_c + dc

            # Box cannot move into a wall or another box
            if self.map[box_next_r][box_next_c] == '#' or (box_next_r, box_next_c) in self.boxes:
                return self.is_game_over

            # Move the box
            self.boxes.remove((next_r, next_c))
            self.boxes.append((box_next_r, box_next_c))

        # Move the player
        self.player_row = next_r
        self.player_col = next_c

        return self.check_win()

    def print_map(self):
        """
        Print the current state of the map for visualization and testing.
        """
        display_map = [row[:] for row in self.map]

        # Place targets
        for r, c in self.targets:
            if display_map[r][c] == ' ':
                display_map[r][c] = 'G'

        # Place boxes
        for r, c in self.boxes:
            display_map[r][c] = 'X'

        # Place player (player takes precedence over empty/target if overlapping, though normally separate)
        display_map[self.player_row][self.player_col] = 'O'

        for row in display_map:
            print(" ".join(row))
```