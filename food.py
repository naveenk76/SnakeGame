import random
from pygame.math import Vector2
from settings import GRID_WIDTH, GRID_HEIGHT


class Food:
    def __init__(self):
        self.randomize([])

    def randomize(self, snake_body):
        while True:
            x = random.randint(0, GRID_WIDTH - 1)
            y = random.randint(0, GRID_HEIGHT - 1)
            pos = Vector2(x, y)
            if pos not in snake_body:
                self.position = pos
                break