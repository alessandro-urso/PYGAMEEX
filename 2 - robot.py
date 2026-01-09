import pygame, sys
from pygame.locals import QUIT
import time

pygame.init()

fenetre = pygame.display.set_mode((400, 300))
pygame.display.set_caption('Mon jeu avec Pygame')
FPS = 60
horloge = pygame.time.Clock()


def dessiner():
    ### changer la couleur de fond de la fenetre 
    fenetre.fill("#9EF9CE")
    # Rectangle
    pygame.draw.rect(fenetre, "#083FD5", (50,10,160,250))
    # Cercle
    pygame.draw.circle(fenetre, "#9EF9F5", (170,60), 40, 4)
    pygame.draw.circle(fenetre, "#9EF9F5", (100,60), 40)  
    pygame.draw.circle(fenetre, "#111111", (170,60), 10, 4)
    pygame.draw.circle(fenetre, "#070707", (100,60), 10)  

    # Ligne
    pygame.draw.line(fenetre, "#A70024", (150, 120), (150,150), 40)
    # Ellipse
    pygame.draw.ellipse(fenetre, "#CE6ADF", (90,170,180,30))
    # Afficher les modifications
    pygame.display.update()

        
while True:
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            sys.exit()
        dessiner()
        horloge.tick(FPS)