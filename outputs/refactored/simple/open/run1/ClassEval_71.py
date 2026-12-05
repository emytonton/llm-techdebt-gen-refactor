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
        """
        self.map = map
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
        """
        for r, row_str in enumerate(self.map):
            for c, char in enumerate(row_str):
                if char == 'O':
                    self.player_row, self.player_col = r, c
                elif char == 'G':
                    self.targets.append((r, c))
                elif char == 'X':
                    self.boxes.append((r, c))
        self.target_count = len(self.targets)

    def check_win(self):
        """
        Check if the game is won. The game is won when all the boxes are placed on target positions.
        And update the value of self.is_game_over.
        :return self.is_game_over: True if all the boxes are placed on target positions, or False otherwise.
        """
        self.is_game_over = all(box in self.targets for box in self.boxes)
        return self.is_game_over

    def move(self, direction):
        """
        Move the player based on the specified direction and check if the game is won.
        :param direction: str, the direction of the player's movement. 
            It can be 'w', 's', 'a', or 'd' representing up, down, left, or right respectively.
        :return: True if the game is won, False otherwise.
        """
        directions = {'w': (-1, 0), 's': (1, 0), 'a': (0, -1), 'd': (0, 1)}
        dr, dc = directions[direction]
        
        # Calculate target position for the player
        nr, nc = self.player_row + dr, self.player_col + dc
        
        # If the player cannot enter the target cell (out of bounds or wall), move is blocked
        if not self._can_enter(nr, nc):
            return self.check_win()
        
        # If the target cell contains a box, attempt to push it
        if (nr, nc) in self.boxes:
            br, bc = nr + dr, nc + dc
            # Box cannot be pushed if target is out of bounds, a wall, or another box
            if not self._can_enter(br, bc) or (br, bc) in self.boxes:
                return self.check_win()
            
            # Update box position
            self.boxes.remove((nr, nc))
            self.boxes.append((br, bc))
        
        # Update player's position and check for win condition
        self.player_row, self.player_col = nr, nc
        return self.check_win()

    def _can_enter(self, r, c):
        """
        Helper method to check if a coordinate is within map boundaries and not a wall.
        """
        return 0 <= r < len(self.map) and 0 <= c < len(self.map[0]) and self.map[r][c] != '#'
