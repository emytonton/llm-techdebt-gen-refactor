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
        for r in range(len(self.map)):
            for c in range(len(self.map[r])):
                char = self.map[r][c]
                if char == 'O':
                    self.player_row = r
                    self.player_col = c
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
        >>> game = PushBoxGame(["#####", "#O  #", "# X #", "#  G#", "#####"]) 
        >>> game.check_win()
        """
        # The game is won if every box is currently located on one of the target positions.
        win = all(box in self.targets for box in self.boxes)
        self.is_game_over = win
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
        # Map direction keys to coordinate changes (row, col)
        directions = {'w': (-1, 0), 's': (1, 0), 'a': (0, -1), 'd': (0, 1)}
        dr, dc = directions[direction]
        
        # Calculate the target position for the player
        nr, nc = self.player_row + dr, self.player_col + dc
        
        # Boundary check for the player
        if not (0 <= nr < len(self.map) and 0 <= nc < len(self.map[0])):
            return self.check_win()
        
        # Wall check: player cannot move into a wall
        if self.map[nr][nc] == '#':
            return self.check_win()
        
        # Box check: if the player moves into a box, try to push it
        if (nr, nc) in self.boxes:
            # Calculate the target position for the box
            br, bc = nr + dr, nc + dc
            
            # Boundary check for the box
            if not (0 <= br < len(self.map) and 0 <= bc < len(self.map[0])):
                return self.check_win()
            
            # Wall check: box cannot be pushed into a wall
            if self.map[br][bc] == '#':
                return self.check_win()
            
            # Box check: box cannot be pushed into another box
            if (br, bc) in self.boxes:
                return self.check_win()
            
            # Push the box: update the box's position in the list
            self.boxes.remove((nr, nc))
            self.boxes.append((br, bc))
        
        # Update player's position
        self.player_row, self.player_col = nr, nc
        
        # Check if this move resulted in a win
        return self.check_win()
