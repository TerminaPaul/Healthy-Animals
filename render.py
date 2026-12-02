import pygame
import os

import game as g


class Render:

    def __init__(self):
        self.screen = pygame.display.set_mode((16*100, 9*100))

    def render(self, game):
        self.screen.fill("White")

        position = (int(game.player.position[0]), int(game.player.position[1]))
        self.screen.blit(pygame.image.load(os.path.join("Assets", "ralsei.png")), position)
        self.render_animal(game.animal)
        pygame.display.flip()

    def render_animal(self, animals):
        for animal in animals:
            self.screen.blit(pygame.image.load(os.sep.join(
                ["Assets", "Animal", animal.species, f"{animal.species}_{animal.color}.png"])), animal.position)


if __name__ == '__main__':

    pygame.init()
    pygame.display.set_caption("Jeu")
    test = Render()
    while True:
        test.render(game=g.Game("render_test_player"))
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
