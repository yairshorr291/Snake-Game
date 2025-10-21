class Apple:
    """Creates an object called an apple"""
    def __init__(self,  x, y, score):
        self.__x = x
        self.__y = y
        self.__score = score
        self.__color = "green"

    def get_location(self):
        """Returns a table (x, y) of the position of the apple"""
        return self.__x, self.__y

    def get_score(self):
        """Returns the score of the apple"""
        return self.__score

    def get_color(self):
        """Returns the color of the apple"""
        return self.__color



