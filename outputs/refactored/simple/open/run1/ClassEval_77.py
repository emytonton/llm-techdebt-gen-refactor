import random

class Snake:
    """
    The Snake class manages the state and logic of a snake game, including 
    movement, food consumption, and game resets.
    """

    SCORE_INCREMENT = 100

    def __init__(self, SCREEN_WIDTH, SCREEN_HEIGHT, BLOCK_SIZE, food_position):
        """
        Initialize the snake's properties.
        :param SCREEN_WIDTH: int, Width of the game screen.
        :param SCREEN_HEIGHT: int, Height of the game screen.
        :param BLOCK_SIZE: int, Size of the movement units.
        :param food_position: tuple, Initial position (x, y) of the food.
        """
        self.SCREEN_WIDTH = SCREEN_WIDTH
        self.SCREEN_HEIGHT = SCREEN_HEIGHT
        self.BLOCK_SIZE = BLOCK_SIZE
        
        self.length = 1
        self.score = 0
        self.food_position = food_position
        # Initialize snake head at the center of the screen
        self.positions = [(self.SCREEN_WIDTH // 2, self.SCREEN_HEIGHT // 2)]

    def move(self, direction):
        """
        Move the snake in the specified direction. 
        Handles eating food, colliding with itself, and standard movement.
        :param direction: tuple, representing the direction of movement (dx, dy).
        :return: None
        """
        dx, dy = direction
        head_x, head_y = self.positions[0]
        new_head = (head_x + dx * self.BLOCK_SIZE, head_y + dy * self.BLOCK_SIZE)

        # Check for collision with the snake's own body
        if new_head in self.positions:
            self.reset()
            return

        # Update positions by adding the new head
        self.positions.insert(0, new_head)

        if new_head == self.food_position:
            self.eat_food()
        else:
            # Maintain current length by removing the tail
            if len(self.positions) > self.length:
                self.positions.pop()

    def random_food_position(self):
        """
        Randomly generate a new food position that does not overlap with the snake's body.
        :return: None
        """
        while True:
            x = random.randrange(0, self.SCREEN_WIDTH, self.BLOCK_SIZE)
            y = random.randrange(0, self.SCREEN_HEIGHT, self.BLOCK_SIZE)
            if (x, y) not in self.positions:
                self.food_position = (x, y)
                break

    def reset(self):
        """
        Reset the snake to its initial state and generate a new food position.
        :return: None
        """
        self.length = 1
        self.score = 0
        self.positions = [(self.SCREEN_WIDTH // 2, self.SCREEN_HEIGHT // 2)]
        self.random_food_position()

    def eat_food(self):
        """
        Increase the snake's length and score, then relocate the food.
        :return: None
        """
        self.length += 1
        self.score += self.SCORE_INCREMENT
        self.random_food_position()
