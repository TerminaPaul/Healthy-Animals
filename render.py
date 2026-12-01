import pygame


class Render:

    def __init__(self):
        self.screen = pygame.display.set_mode((16*100, 9*100))

    def render(self, game):
        self.screen.fill("White")

        position = (int(game.player.position[0]), int(game.player.position[1]))
        self.screen.blit(pygame.image.load("Assets/test.png"), position)
        pygame.display.flip()


if __name__ == '__main__':
    import game

    pygame.init()
    pygame.display.set_caption("Jeu")
    test = Render()
    while True:
        test.render(game=game.Game("render_test_player"))
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
