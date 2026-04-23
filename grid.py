import numpy as np

class Grid:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.grid = np.zeros((height, width))

    def add_obstacle(self, x, y):
        self.grid[y][x] = 1

    def is_obstacle(self, x, y):
        return self.grid[y][x] == 1