import game_parameters
import bomb
import apple
import snake


class Game:
    """Creates a game"""
    NUM_OF_APPLE = 3
    NUM_OF_BOMBS = 1
    GROWTH_PARAMETER = 3

    def __init__(self):
        self.__score = 0
        self.__snake = snake.Snake()
        self.__apples = []
        self.__bomb = None
        self.add_bom()
        self.add_apples()

    def occupied_cells(self):
        """Returns a list of the cells occupied in the game"""
        lst = []
        lst += self.__snake.get_location()
        if self.__apples:
            for apl in self.__apples:
                lst.append(apl.get_location)
        if self.__bomb:
            lst += self.__bomb.get_bomb_coordinates()
        return list(set(lst))

    def cells_to_draw(self):
        """Returns a list of Tappel of the cells occupied with the color"""
        lst = []
        for x, y in self.__bomb.get_bomb_coordinates():
            if (x, y) in self.cell_list():
                lst.append((x, y, self.__bomb.get_color()))
        for x, y in self.__snake.get_location():
            if (x, y) in self.cell_list() and (
                    x, y, self.__bomb.get_color()) not in lst:
                lst.append((x, y, self.__snake.get_color()))
        for apl in self.__apples:
            x, y = apl.get_location()
            lst.append((x, y, apl.get_color()))
        return lst

    def out_of_board_snake(self):
        """Returns Boolean value if the snake is off the board"""
        head_of_snake = self.__snake.get_location()[-1]
        if head_of_snake not in self.cell_list():
            return False
        return True

    def cell_list(self):
        """Returns a list of all the cells in the game"""
        return [(i, j) for i in range(game_parameters.WIDTH) for j in
                range(game_parameters.HEIGHT)]

    def add_apples(self):
        """Adds apples as needed and returns true or false according
         to success"""
        if len(self.__apples) == Game.NUM_OF_APPLE:
            return True
        for i in range(len(self.__apples), Game.NUM_OF_APPLE):
            if len(self.occupied_cells()) == \
                    game_parameters.HEIGHT * game_parameters.WIDTH:
                return False
            flag = True
            while flag:
                apl = apple.Apple(*game_parameters.get_random_apple_data())
                if apl.get_location() not in self.occupied_cells():
                    self.__apples.append(apl)
                    flag = False
        return True

    def eat_apple(self):
        """Tests if the snake has eaten an apple and updates the growth
         and score according to the apple"""
        head_of_snake = self.__snake.get_location()[-1]
        for index, apple in enumerate(self.__apples):
            if apple.get_location() == head_of_snake:
                self.__snake.set_growth(Game.GROWTH_PARAMETER)
                self.__score += apple.get_score()
                self.__apples.pop(index)
                return

    def add_bom(self):
        """Adds a bomb to the game"""
        if self.__bomb is None:
            flag = True
            while flag:
                boom = bomb.Bomb(*game_parameters.get_random_bomb_data())
                if boom.get_bomb_coordinates() not in self.occupied_cells():
                    self.__bomb = boom
                    flag = False

    def manage_bomb(self):
        """Manages the bomb in each iteration"""
        if self.__bomb.get_color() == "red":
            self.__bomb.reduce_time()
            self.__bomb.should_explode()
        else:
            self.__bomb.increase_explosion_radius()
            if self.__bomb.is_finish():
                self.__bomb = None

    def check_bom_damge(self):
        """Checks the top of the bomb and updates the game accordingly"""
        if self.__bomb is not None:
            for coordinate_bomb in self.__bomb.get_bomb_coordinates():
                for index, apple in enumerate(self.__apples):
                    if apple.get_location() == coordinate_bomb:
                        self.__apples.pop(index)
            for coordinate_bomb in self.__bomb.get_bomb_coordinates():
                for cordinate_snake in self.__snake.get_location():
                    if cordinate_snake == coordinate_bomb:
                        return False
        return True

    def move_snake(self, direction):
        """Moves the snake by the input"""
        self.__snake.set_direction(direction)
        self.__snake.move()

    def touching_body(self):
        """Checks if the snake collides with itself
        and returns truth or falsehood accordingly"""
        body_of_snake = self.__snake.get_location()[:-1]
        head_of_snake = self.__snake.get_location()[-1]
        if head_of_snake in body_of_snake:
            return False
        return True

    def head_touching_boom(self):
        """Checks if the snake's head collided with the bomb"""
        head_of_snake = self.__snake.get_location()[-1]
        for coord in self.__bomb.get_bomb_coordinates():
            if head_of_snake == coord:
                return False
        return True

    def get_score(self):
        """Returns the score in the game"""
        return self.__score

    def bump_into(self):
        """Checks if the snake ate an apple
        And returns truth or falsehood if the serpent collided
         with itself or with a bomb or a wall"""
        self.eat_apple()
        return self.head_touching_boom() and self.touching_body() and\
               self.__snake.get_location()[-1] in self.cell_list()
