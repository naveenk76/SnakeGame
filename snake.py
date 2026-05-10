from pygame.math import Vector2


class Snake:
    def __init__(self):
        self.reset()

    def reset(self):
        self.body = [
            Vector2(10, 10),
            Vector2(9, 10),
            Vector2(8, 10),
        ]
        self.direction = Vector2(1, 0)
        self.new_block = False

    def move(self):
        if self.new_block:
            body_copy = self.body[:]
            body_copy.insert(0, body_copy[0] + self.direction)
            self.body = body_copy
            self.new_block = False
        else:
            body_copy = self.body[:-1]
            body_copy.insert(0, body_copy[0] + self.direction)
            self.body = body_copy

    def grow(self):
        self.new_block = True

    def check_self_collision(self):
        return self.body[0] in self.body[1:]