import os
import json
import random


class Decease:
    def __init__(self, decease="decease1"):
        decease = Decease.load_decease()[decease]
        self.name = decease["name"]
        self.day = decease["day"]

    @staticmethod
    def add_deceases(day: int):
        decease = []
        for nb_deceases in range(1, 2):
            zerrz = []
            for decease in list(Decease.load_decease()):
                if int(Decease.load_decease()[decease]["day"]) <= day:
                    zerrz += decease
                print(zerrz)
            random.choices(zerrz)

            decease.append(zerrz)

    @staticmethod
    def load_decease():
        with open(os.sep.join(["data", "decease.json"])) as decease:
            return json.loads(decease.read())


if __name__ == '__main__':
    test_decease = Decease()
    print(vars(test_decease))

    print(Decease.add_deceases(2))
