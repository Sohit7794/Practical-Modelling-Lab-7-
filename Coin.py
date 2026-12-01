class Coin:
    def __init__(self):
        self.side = "Heads"
        self.value = 0

    def show(self):
        return self.side

    def turn(self):
        if self.side == "Heads":
            self.side = "Tails"
        else:
            self.side = "Heads"

    def setValue(self, value):
        self.value = int(value)

    def getValue(self):
        return int(self.value)

    def flip(self):
        import random
        if random.randint(0, 1) == 0:
            self.side = "Heads"
        else:
            self.side = "Tails"
