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
        deceases = []
        for decease in list(Decease.load_decease()):
            if int(Decease.load_decease()[decease]["day"]) <= day:
                deceases.append(decease)
        random_deceases = []

        for nb_deceases in range(0, 2):
            random_decease = random.choice(deceases)
            random_deceases.append(random_decease)
            deceases.remove(random_decease)
        return random_deceases

    @staticmethod
    def load_decease():
        with open(os.sep.join(["data", "decease.json"])) as decease:
            return json.loads(decease.read())

    def __str__(self):
        return (
            f"{'Name'.ljust(8)} : {self.name}\n"
            f"{'Day'.ljust(8)} : {self.day}\n"
        )


if __name__ == '__main__':
    test_decease = Decease()

    print(Decease.add_deceases(2))
