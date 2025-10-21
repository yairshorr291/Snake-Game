class Bomb:
    """Creates a bomb object and updates it"""

    def __init__(self, x, y, radius, time):
        self.__x = x
        self.__y = y
        self.__radius = radius
        self.__color = "red"
        self.__time = time
        self.__curr_radius = 0

    def reduce_time(self):
        """Each call updates the time left for the bomb"""
        self.__time -= 1

    def should_explode(self):
        """Checks if the bomb has exploded
        and if so updates the color to orange"""
        if self.__time == 0:
            self.__color = "orange"


    def increase_explosion_radius(self):
        """Updates the remaining time after the explosion"""
        self.__curr_radius += 1

    def get_bomb_coordinates(self):
        """Returns the locations of the bomb"""
        x = self.__x
        y = self.__y
        r = self.__curr_radius
        return [(u, v) for u in range(x - r, x + r + 1)  for v in
                range(y - r, y + r + 1) if abs(x - u) + abs(y - v) == r]

    def is_finish(self):
        """Returns Boolean value if the total time of the bomb runs out"""
        return self.__curr_radius == self.__radius + 1

    def get_color(self):
        """Returns the current color of the bomb"""
        return self.__color
