from Coin import Coin
from Die import Die


def ThreeMatches():
    coin1 = Coin()
    coin2 = Coin()
    coin3 = Coin()

    input("Press Enter to start flipping the coins.")

    while True:
        coin1.flip()
        coin2.flip()
        coin3.flip()

        print("Coin 1:", coin1.show())
        print("Coin 2:", coin2.show())
        print("Coin 3:", coin3.show())

        if coin1.show() == coin2.show() == coin3.show():
            print("All three coins match!")
            break

        input("Press Enter to flip again.")


def countDiceResults():
    dice = []

    for i in range(100):
        dice.append(Die())

    counts = {}

    for die in dice:
        result = die.roll()
        if result in counts:
            counts[result] += 1
        else:
            counts[result] = 1

    print("Results from rolling 100 dice:")
    for value in sorted(counts):
        print(value, "occurred", counts[value], "times")


if __name__ == "__main__":
    ThreeMatches()
    countDiceResults()
