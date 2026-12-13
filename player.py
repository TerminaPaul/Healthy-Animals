import math


class Player:
    def __init__(self, name: str = "Pablo", speed: int = 10, inventory_size: int = 3):
        self.name = str(name)
        self.position = [0, 0]
        self.__speed = int(speed)*10
        self.inventory = []
        for length in range(0, int(inventory_size)):
            self.inventory.append("")

    def move(self, dx=0, dy=0, dt=0):
        if dx == 0 and dy == 0:
            return
        angle = math.atan2(dy, dx)
        move_x = math.cos(angle) if dx != 0 else 0
        move_y = math.sin(angle) if dy != 0 else 0
        self.position[0] += move_x * self.__speed * dt
        self.position[1] += move_y * self.__speed * dt

    def __str__(self):
        items = f""
        for n, item in enumerate(self.inventory):
            if not item:
                item = None
            items += f"{item}\n"
            if n != len(self.inventory):
                items += f"{"".ljust(13)}"
        return (
            f"{'Name'.ljust(10)} : {self.name}\n"
            f"{'Position'.ljust(10)} : x = {self.position[0]}\n{' '*12} y = {self.position[1]}\n"
            f"{'Speed'.ljust(10)} : {self.__speed}\n"
            f"{'Inventory'.ljust(10)} : {items}\n"
        )


if __name__ == '__main__':
    test_player = Player(name="test_player")
    print(test_player)
