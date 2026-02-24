import pygame
import bouton
import config
import play
from bouton import B
pygame.init()
fenetre = pygame.display.set_mode((800, 450))
font = pygame.font.SysFont('Arial', 25)
horloge = pygame.time.Clock()
music=True

# Bouton retour
Retour=B("RETOUR","white",20, 800, 100, 40)
Fond=B("Changer arrière plan","white",600, 200, 400, 80)
Music=B("Musique","white",600, 350, 400, 80)
Plein=B("Plein écran","white",600,500,400,80)

def run_settings():
    global music
    satourne = True
    while satourne:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                satourne = False
            
            if Music.click(event):
                if music == True:
                    music = False
                    pygame.mixer.music.stop()
                else:
                    music = True
                    pygame.mixer.music.play(-1)
            
            if Retour.click(event):
                if config.menuu== False:
                    satourne=False
                if config.menuu==True:
                    config.menuu=False
                    satourne=False
            
            if Fond.click(event):
                #gris
                if config.couleur == (75,75,75):
                    config.couleur=(128, 0, 255)
                
                #bleu
                elif config.couleur == (128, 0, 255):
                    config.couleur=(119,181,254)
                
                #violet
                elif config.couleur == (119,181,254):
                    config.couleur = (75,75,75)
                    
            if Plein.click(event):
                if play.LARGEUR== 1600 and play.HAUTEUR== 900:
                    play.LARGEUR= 800
                    play.HAUTEUR= 450
                else:
                    play.LARGEUR = 1600
                    play.HAUTEUR = 900
                    
                

        fenetre.fill(config.couleur)

        # Texte
        text_surface = font.render("EN COURS DE DÉVELOPPEMENT ...", True, (0, 0, 0))
        fenetre.blit(text_surface, (600, 100))

        # Bouton retour
        Plein.afficher(fenetre)
        Music.afficher(fenetre)
        Retour.afficher(fenetre)
        Fond.afficher(fenetre)
        pygame.display.update()
        horloge.tick(60)

