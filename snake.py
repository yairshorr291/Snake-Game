class Snake:
    """Creates a snake object and moves it according to input"""
    DIRECTION = {"Up": (0, 1), "Down": (0, -1), "Right": (1, 0),
                 "Left": (-1, 0)}

    def __init__(self):
        self.__locations = [(10, 8), (10, 9), (10, 10)]
        self.__direction = "Up"
        self.__color = 'black'
        self.__growth_parameter = 0

    def move(self):
        """Moves the snake by input"""
        head = self.__locations[-1]
        x = self.DIRECTION[self.__direction][0]
        y = self.DIRECTION[self.__direction][1]
        self.__locations.append((head[0] + x, head[1] + y))
        if self.__growth_parameter == 0:
            self.__locations.pop(0)
        else:
            self.__growth_parameter -= 1

    def set_direction(self, direction):
        """Receives input and checks if valid then updates"""
        if direction is None or self.DIRECTION[self.__direction][0] + \
                self.DIRECTION[direction][0] == 0:
            return
        self.__direction = direction

    def get_location(self):
        """Returns a list of snakes of (x, y) of the snake"""
        return self.__locations

    def set_growth(self, num):
        """Gets a number and updates the growth"""
        self.__growth_parameter += num

    def get_color(self):
        """Returns the color of the snake"""
        return self.__color


