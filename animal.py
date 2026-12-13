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

    def __str__(self):
        return (
            f"{'Id'.ljust(8)} : {self.__id}\n"
            f"{'Specie'.ljust(8)} : {self.species}\n"
            f"{'Name'.ljust(8)} : {self.name}\n"
            f"{'Sex'.ljust(8)} : {self.__sex}\n"
            f"{'Color'.ljust(8)} : {self.color}\n"
            f"{'Decease'.ljust(8)} : {self.__decease}\n"
            f"{'Position'.ljust(8)} : x = {self.position[0]}\n{' '*10} y = {self.position[1]}\n"
        )


if __name__ == '__main__':
    test_animal = Animal(name="Pablo", species="Dog", sex="Male")
    print(test_animal)
    test_animal2 = Animal(name="Michelle", species="Cat", sex="Female")
    print(test_animal2)
