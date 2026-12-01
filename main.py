import pygame

import render
import game


class Main:
    def __init__(self):
        self.running = True
        self.game = game.Game()
        self.render = render.Render()
        print(vars(self.game.player))

    def event(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
        keys = pygame.key.get_pressed()
        dx = int(keys[pygame.K_d]) - int(keys[pygame.K_a])
        dy = int(keys[pygame.K_s]) - int(keys[pygame.K_w])
        self.game.player.move(dx=dx, dy=dy)

    def run(self):
        while self.running:
            self.event()
            self.render.render(self.game)


if __name__ == "__main__":
    pygame.init()
    pygame.display.set_caption("Healthy Animals")
    game = Main()
    game.run()
