import pygame
import bouton
import config
from bouton import B
pygame.init()
fenetre = pygame.display.set_mode((1600, 900))
font = pygame.font.SysFont('Arial', 25)
font2 = pygame.font.SysFont('Arial', 50)
horloge = pygame.time.Clock()

# Bouton retour
Retour = B("RETOUR","white",20, 800, 100, 40)

def run_credit():
    satourne = True
    while satourne:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                satourne = False

            # Clique sur bouton retour
            if Retour.click(event):
                    satourne = False

        fenetre.fill((119, 181, 254))

        # Titre et auteurs
        pygame.draw.rect(fenetre, "white", [600, 75 , 400, 80], 80)
        fenetre.blit(font.render("CREDITS", True, (0, 0, 0)), (750, 95))
        fenetre.blit(font2.render("AUTHORS  :  Tom , Andrit , Nathan", True, (0, 0, 0)), (425, 400))

        # Bouton retour
        Retour.afficher(fenetre)

        pygame.display.update()
        horloge.tick(60)
