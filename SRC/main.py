import pygame
import random







def main():
    pygame.init()
    pygame.display.set_caption("Save Game")
    resolution = (800,1600)
    screen = pygame.display.set_mode(resolution)
    running = True
    #space for game loop.
    while running:
        for event in pygame.event.get():
            if event == pygame.quit:
                running = False



    pygame.quit()
    print("we have left the game") 





if __name__ == "__main__":
    main()
