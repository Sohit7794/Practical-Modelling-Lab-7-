from Coin import Coin

coin1 = Coin()
coin2 = Coin()

print("Coin 1:", coin1.show())
print("Coin 2:", coin2.show())

coin1.turn()
print("Coin 1 after turning:", coin1.show())
print("Coin 2:", coin2.show())

coin2.turn()
print("Coin 2 after turning:", coin2.show())

coin1.setValue(10)
coin2.setValue(5)

print("Coin 1 value:", coin1.getValue())
print("Coin 2 value:", coin2.getValue())
