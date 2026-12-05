```python
class PushBoxGame:
    """
    This class implements a functionality of a sokoban game, where the player needs to move boxes to designated targets in order to win.
    """

    DIRECTIONS = {
        'w': (-1, 0),
        's': (1, 0),
        'a': (0, -1),
        'd': (0, 1)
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
        
        for r, row in enumerate(self.map):
            for c, char in enumerate(row):
                if 'O' in char:
                    self.player_row, self.player_col = r, c
                if 'X' in char:
                    self.boxes.append((r, c))
                if 'G' in char:
                    self.targets.append((r, c))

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
        if not self.boxes:
            self.is_game_over = False
            return self.is_game_over

        self.is_game_over = all(box in self.targets for box in self.boxes)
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
        if direction not in self.DIRECTIONS:
            return self.is_game_over

        dr, dc = self.DIRECTIONS[direction]
        new_r = self.player_row + dr
        new_c = self.player_col + dc

        # Check for walls
        if self.map[new_r][new_c] == '#':
            return self.is_game_over

        # Check if there is a box at the new position
        if (new_r, new_c) in self.boxes:
            box_new_r = new_r + dr
            box_new_c = new_c + dc
            # If the space behind the box is a wall or another box, we cannot move
            if self.map[box_new_r][box_new_c] == '#' or (box_new_r, box_new_c) in self.boxes:
                return self.is_game_over
            
            # Move the box
            self.boxes.remove((new_r, new_c))
            self.boxes.append((box_new_r, box_new_c))

        # Move the player
        self.player_row = new_r
        self.player_col = new_c

        # Check win condition
        return self.check_win()

    def print_map(self):
        """
        Utility method to print the map (useful for doctests).
        """
        display_map = [row[:] for row in self.map]
        
        # Reset dynamic elements to empty spaces, preserving walls
        for r in range(len(display_map)):
            for c in range(len(display_map[r])):
                if display_map[r][c] != '#':
                    display_map[r][c] = ' '

        # Overlay targets, boxes, and player
        for target in self.targets:
            display_map[target[0]][target[1]] = 'G'

        for box in self.boxes:
            display_map[box[0]][box[1]] = 'X'

        display_map[self.player_row][self.player_col] = 'O'

        for row in display_map:
            print(" ".join(row))
```