import random

class Die:
    def __init__(self, size=6):
        self.size = size
        self.value = 1

    def roll(self):
        self.value = random.randint(1, self.size)
        return self.value

    def show(self):
        return self.value

    def setSize(self, size):
        if size >= 1:
            self.size = size
            if self.value > self.size:
                self.value = self.size
