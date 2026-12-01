import pygame

import render
import player
import game


class Main:
    def __init__(self):
        self.running = True
        self.game = game.Game()
        self.render = render.Render()
        self.animals = []
        print(vars(self.game.player))

    def event(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            self.game.player.move(dy=-1)
        if keys[pygame.K_a]:
            self.game.player.move(dx=-1)
        if keys[pygame.K_s]:
            self.game.player.move(dy=1)
        if keys[pygame.K_d]:
            self.game.player.move(dx=1)

    def run(self):
        while self.running:
            self.event()
            self.render.render(self.game)


if __name__ == "__main__":
    pygame.init()
    pygame.display.set_caption("Healthy Animals")
    game = Main()
    game.run()
