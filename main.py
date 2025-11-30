import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    game_running = True
    clock = pygame.time.Clock()
    dt = 0

    while game_running:
        log_state()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_running = False
        
        screen.fill("black")
        pygame.display.flip()
        
        # limit the framerate to 60 FPS
        dt = clock.tick(60) / 1000




if __name__ == "__main__":
    main()
