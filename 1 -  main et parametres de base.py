import pygame, sys
from pygame.locals import QUIT
import time 


pygame.init

fenetre = pygame.display.set_mode((400, 300))
pygame.display.set_caption("Pygame!!!")

FPS = 60
horloge = pygame.time.Clock()



while True:
    temps = time.time()
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            sys.exit()
        

    horloge.tick(FPS)
    fenetre.fill("white")   
    print ("durée en s: ", time.time() - temps) 
    pygame.display.update() 