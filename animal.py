import json
import os
import random
import decease


class Animal:
    def __init__(self, species: str, name: str, sex: str = "Male" or "Female", position: tuple[int, int] = (0, 0)):
        animal = Animal.load_animal(species.lower())
        self.__id = id(animal)
        self.species = animal["species"]
        self.name = str(name)
        if str(sex).lower() not in ("male", "female"):
            sex = random.choice(["Male", "Female"])
        self.__sex = str(sex).capitalize()
        self.color = random.choices(list(animal["color"].keys()), weights=list(animal["color"].values()))[0]
        self.__decease = decease.Decease
        self.position = list(position)

    @staticmethod
    def load_animal(animal):
        with open(os.sep.join(["data", "species.json"])) as species:
            species = species.read()
            if animal not in (json.loads(species).keys()):
                animal = 'dog'
            return json.loads(species)[animal]


if __name__ == '__main__':
    test_animal = Animal(name="Pablo", species="Dog", sex="Male")
    print(vars(test_animal))
    test_animal2 = Animal(name="Michelle", species="Cat", sex="Female")
    print(vars(test_animal2))
