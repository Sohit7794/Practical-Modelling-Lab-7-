class Bottle:
    def __init__(self, capacity, content=0):
        self.capacity = int(capacity)
        self.content = int(content)

        if self.capacity < 0:
            self.capacity = 0

        if self.content < 0:
            self.content = 0

        if self.content > self.capacity:
            self.content = self.capacity

    def getCapacity(self):
        return int(self.capacity)

    def setCapacity(self, n):
        n = int(n)
        if n >= 0:
            self.capacity = n
            if self.content > self.capacity:
                self.content = self.capacity

    def getContent(self):
        return int(self.content)

    def setContent(self, n):
        n = int(n)
        if n < 0:
            self.content = 0
        elif n > self.capacity:
            self.content = self.capacity
        else:
            self.content = n

    def addContent(self, n):
        n = int(n)
        if n > 0:
            self.content = min(self.capacity, self.content + n)

    def full(self):
        return self.content == self.capacity


bottle = Bottle(1000)

print("Capacity:", bottle.getCapacity(), "ml")
print("Current content:", bottle.getContent(), "ml")

bottle.setContent(300)
print("After adding 300 ml:", bottle.getContent(), "ml")

bottle.addContent(500)
print("After adding another 500 ml:", bottle.getContent(), "ml")

bottle.addContent(400)
print("After trying to add 400 ml:", bottle.getContent(), "ml")
print("Is the bottle full?", bottle.full())

bottle.setCapacity(1500)
print("New capacity:", bottle.getCapacity(), "ml")
