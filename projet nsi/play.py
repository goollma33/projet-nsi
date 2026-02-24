import pygame
import salle
import random
import bouton
import config
import settings
from bouton import B

pygame.init()

# ---------- CONFIG ----------
LARGEUR, HAUTEUR = 1600, 900
fenetre = pygame.display.set_mode((LARGEUR, HAUTEUR))
pygame.display.set_caption("Couloir de Téléportation")
police_titre = pygame.font.Font(None, 70)
police_ui = pygame.font.Font(None, 50)
horloge = pygame.time.Clock()
cooldown = 2500  


# ---------- CONSTANTES ----------
VITESSE = 7
COULOIR = pygame.Rect(LARGEUR//2 - 600, HAUTEUR//2 - 90, 1200, 180)
PORTES = [pygame.Rect(COULOIR.x + x, COULOIR.y + y, 45, 95) for x, y in
          [(140, -110), (320, COULOIR.height + 15), (650, -110), (1050, COULOIR.height + 15), (1150, -110)]]
POSITIONS_SALLES = [(400, 400), (800, 450), (1200, 650), (1200, 450), (800, 650)]
RETOUR=B("RETOUR","Blue",LARGEUR//2 - 160, HAUTEUR - 140, 320, 80)


def run_play():
    joueurF = pygame.image.load("veFace.png")
    joueurDo = pygame.image.load("veDos.png")
    joueurG = pygame.image.load("veGauche.png")
    joueurDr = pygame.image.load("veDroite.png")
    joueur_image = joueurF
    joueur = joueurF.get_rect()
    joueur.center = (COULOIR.x + 40, COULOIR.centery)
    etat = "couloir"
    numero_salle = 1
    offset_transition = 0
    sens_transition = 1
    dernier_clic = 0          # MODIF : maintenant local à run_play
    espace_en_cours = False 

    def afficher_texte(texte, x, y, ui=False):
        police = police_ui if ui else police_titre
        couleur = (0,0,0) if ui else (255,255,255)
        fenetre.blit(police.render(texte, True, couleur), (x, y))

    def deplacer_joueur():
        nonlocal joueur_image, dernier_clic, espace_en_cours
        touches = pygame.key.get_pressed()
        nouveau = joueur.copy()
        temps_actuel = pygame.time.get_ticks()
        #avancer
        if touches[pygame.K_UP]:
            nouveau.y -= VITESSE
            joueur_image = joueurDo
        if touches[pygame.K_DOWN]:
            nouveau.y += VITESSE
            joueur_image = joueurF
        if touches[pygame.K_LEFT]:
            nouveau.x -= VITESSE
            joueur_image = joueurG
        if touches[pygame.K_RIGHT]:
            nouveau.x += VITESSE
            joueur_image = joueurDr
        #dash
        if touches[pygame.K_SPACE]:
            if not espace_en_cours and (temps_actuel - dernier_clic >= cooldown):
                if joueur_image == joueurDo:
                    nouveau.y -= VITESSE*20
                elif joueur_image == joueurF:
                    nouveau.y += VITESSE*20
                elif joueur_image == joueurDr:
                    nouveau.x += VITESSE*20
                elif joueur_image == joueurG:
                    nouveau.x -= VITESSE*20
                dernier_clic = temps_actuel
                espace_en_cours = True
        else:
            espace_en_cours = False
        if COULOIR.colliderect(nouveau) or any(p.colliderect(nouveau) for p in PORTES):
            return nouveau
        return joueur


    def verifier_portes():
        nonlocal etat, numero_salle, offset_transition, sens_transition
        for porte in PORTES:
            if porte.colliderect(joueur):
                numero_salle = random.randint(1, len(POSITIONS_SALLES))
                sens_transition = 1
                offset_transition = 0
                etat = "transition"      

    def dessiner_couloir():
        fenetre.fill((10,10,10))
        pygame.draw.rect(fenetre, (40,40,40), (COULOIR.x, COULOIR.y-25, COULOIR.width, 25))
        pygame.draw.rect(fenetre, (50,50,50), (COULOIR.x, COULOIR.y+COULOIR.height, COULOIR.width, 25))
        pygame.draw.rect(fenetre, (80,80,80), COULOIR, border_radius=16)
        pygame.draw.rect(fenetre, (30,30,30), COULOIR, 6, border_radius=16)
        for p in PORTES:
            pygame.draw.rect(fenetre, (120,10,10), p, border_radius=10)
            pygame.draw.rect(fenetre, (250,80,80), p, 4, border_radius=10)
        fenetre.blit(joueur_image, joueur)
        afficher_texte("LE DESTIN DSI 2RA DE TON SORT", 400, 100)

    def dessiner_salle():
        salle.salleplay()

    def gerer_clic_retour(event):
        nonlocal etat, sens_transition, offset_transition
        if RETOUR.click(event):
            sens_transition = -1
            offset_transition = 0
            etat = "transition"

    def jouer_transition():
        nonlocal etat, offset_transition
        offset_transition += 25
        if sens_transition == 1:
            dessiner_salle()
            if offset_transition >= LARGEUR: etat = "salle"
        else:
            dessiner_couloir()
            if offset_transition >= LARGEUR:
                etat = "couloir"
                joueur.center = (COULOIR.x + 40, COULOIR.centery)


    font = pygame.font.SysFont('Arial', 25)
    horloge = pygame.time.Clock()

# ----- Définition des coordonnées des boutons ----- #
    Quitter=B("Quitter","red",1250, 50,150, 50,)


    running = True
    while running:
        touches = pygame.key.get_pressed()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if Quitter.click(event):
                    running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    if config.menuu == False:
                        config.menuu = True
                        settings.run_settings()

                        
            if etat == "salle":
                gerer_clic_retour(event)
        if etat == "couloir":
            joueur = deplacer_joueur()
            verifier_portes()
            dessiner_couloir()
        elif etat == "salle":
            dessiner_salle()
        elif etat == "transition":
            jouer_transition()
        Quitter.afficher(fenetre)
        pygame.display.update()
        horloge.tick(60)

