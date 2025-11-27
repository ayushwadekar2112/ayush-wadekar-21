import pygame
import time
import random

HEIGHT ,WIDTH = 1000, 800
WIN=pygame.display.set_mode((HEIGHT, WIDTH))
pygame.display.set_caption("SPACE DODGER")

def main():
    run = True

    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
                break
    
    pygame.quit()
if __name__ == "__main__":
    main()
    

    