import player


class Game:
    def __init__(self, player_name="player_name"):
        self.player = player.Player(name=player_name)
        self.animals = []


if __name__ == '__main__':
    test_game = Game()
    print(vars(test_game.player))
