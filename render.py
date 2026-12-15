import pygame
import os

import game as g


class Render:

    def __init__(self, scale=3, game=g.Game("render_test_player")):
        self.scale = scale
        self.screen = pygame.display.set_mode((32*16*scale, 32*9*scale))
        self.game = game

    def render(self):
        self.screen.fill("White")
        self.render_player()
        self.render_animal()
        pygame.display.flip()

    def render_player(self):
        position = (int(self.game.player.position[0] * self.scale), int(self.game.player.position[1] * self.scale))
        self.screen.blit(pygame.transform.scale(pygame.image.load(os.path.join("Assets", "ralsei.png")).convert_alpha(),
                                                (pygame.image.load(os.path.join("Assets", "ralsei.png"))
                                                 .get_rect()[3] * self.scale,
                                                 pygame.image.load(os.path.join("Assets", "ralsei.png"))
                                                 .get_rect()[3] * self.scale)), position)

    def render_animal(self):
        for animal in self.game.animals:
            position = (int(animal.position[0] * self.scale), int(animal.position[1] * self.scale))
            self.screen.blit(pygame.image.load(os.sep.join(
                ["Assets", "Animal", animal.species, f"{animal.species}_{animal.color}.png"])), position)


if __name__ == '__main__':

    pygame.init()
    pygame.display.set_caption("Jeu")
    test = Render(scale=1)
    test.render()
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
