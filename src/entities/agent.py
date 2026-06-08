class Agent:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.alive = True

    def move(self, dx, dy):
        self.x += dx
        self.y += dy

    def get_position(self):
        return (self.x, self.y)

    def is_alive(self):
        return self.alive

    def die(self):
        self.alive = False
    
    def reset(self, x, y):
        self.x = x
        self.y = y
        self.alive = True