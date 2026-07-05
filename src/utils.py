class Smoothener:

    def __init__(self, alpha=0.3):
        self.alpha = alpha
        self.prev_x = 0
        self.prev_y = 0

    def smooth(self, x, y):

        self.prev_x = self.prev_x + (x - self.prev_x) * self.alpha
        self.prev_y = self.prev_y + (y - self.prev_y) * self.alpha

        return self.prev_x, self.prev_y