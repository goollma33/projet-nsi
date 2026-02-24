import pygame
import config
import settings
import salle
from bouton import B

# ================== CONFIGURATION ==================
LARGEUR, HAUTEUR = 1600, 900
fenetre = pygame.display.get_surface()  # utilisation de la fenêtre du menu
VITESSE = 7
DASH_VITESSE = 100  # Vitesse du dash
DASH_COOLDOWN = 1000  # Cooldown du dash en millisecondes (1 seconde)
FPS = 60

COULOIR = pygame.Rect(LARGEUR // 2 - 600, HAUTEUR // 2 - 90, 1200, 180)

# ================== PORTES → SALLES ==================
PORTES = [
    {"rect": pygame.Rect(COULOIR.x + 140, COULOIR.y - 110, 45, 95), "salle": 1},
    {"rect": pygame.Rect(COULOIR.x + 320, COULOIR.y + COULOIR.height + 15, 45, 95), "salle": 2},
    {"rect": pygame.Rect(COULOIR.x + 650, COULOIR.y - 110, 45, 95), "salle": 3},
    {"rect": pygame.Rect(COULOIR.x + 1050, COULOIR.y + COULOIR.height + 15, 45, 95), "salle": 4},
    {"rect": pygame.Rect(COULOIR.x + 1150, COULOIR.y - 110, 45, 95), "salle": 5},
]

# ================== BOUTONS ==================
RETOUR = B("RETOUR", "Blue", LARGEUR // 2 - 160, HAUTEUR - 140, 320, 80)
QUITTER = B("QUITTER", "Red", 1250, 50, 150, 50)

# ================== DASH ==================
def run_play():

    horloge = pygame.time.Clock()

    # ---------- Chargement des images du joueur ----------
    joueur_images = {
        "haut": pygame.image.load("veDos.png"),
        "bas": pygame.image.load("veFace.png"),
        "gauche": pygame.image.load("veGauche.png"),
        "droite": pygame.image.load("veDroite.png"),
    }

    joueur_image = joueur_images["bas"]
    joueur = joueur_image.get_rect()
    joueur.center = (COULOIR.x + 40, COULOIR.centery)

    # ---------- État ----------
    etat = "couloir"
    salle_actuelle = None
    dernier_dash = 0
    espace_en_cours = False

    # ================== BOUCLE JEU ==================
    running = True
    while running:

        # ---------- EVENTS ----------
        for event in pygame.event.get():

            # Ouvrir menu settings avec Échap
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    import settings  # si ce n'est pas déjà importé
                    settings.run_settings()  # ouvre le menu settings et revient au jeu

            # Quitter
            if QUITTER.click(event):
                running = False
                return

            # Retour depuis une salle
            if etat == "salle" and RETOUR.click(event):
                etat = "couloir"
                joueur.center = (COULOIR.x + 40, COULOIR.centery)

        # ---------- LOGIQUE DE DÉPLACEMENT DU JOUEUR ----------
        touches = pygame.key.get_pressed()
        nouveau = joueur.copy()
        temps_actuel = pygame.time.get_ticks()

        # Dash (appui sur la touche Espace)
        if touches[pygame.K_SPACE]:
            if not espace_en_cours and (temps_actuel - dernier_dash >= DASH_COOLDOWN):
                if joueur_image == joueur_images["haut"]:
                    nouveau.y -= DASH_VITESSE
                elif joueur_image == joueur_images["bas"]:
                    nouveau.y += DASH_VITESSE
                elif joueur_image == joueur_images["gauche"]:
                    nouveau.x -= DASH_VITESSE
                elif joueur_image == joueur_images["droite"]:
                    nouveau.x += DASH_VITESSE
                dernier_dash = temps_actuel
                espace_en_cours = True
        else:
            espace_en_cours = False

        # Déplacement normal
        if touches[pygame.K_UP]:
            nouveau.y -= VITESSE
            joueur_image = joueur_images["haut"]
        if touches[pygame.K_DOWN]:
            nouveau.y += VITESSE
            joueur_image = joueur_images["bas"]
        if touches[pygame.K_LEFT]:
            nouveau.x -= VITESSE
            joueur_image = joueur_images["gauche"]
        if touches[pygame.K_RIGHT]:
            nouveau.x += VITESSE
            joueur_image = joueur_images["droite"]

        # Limites du joueur
        if COULOIR.colliderect(nouveau) or any(p["rect"].colliderect(nouveau) for p in PORTES):
            joueur = nouveau

        # Détection des portes
        for porte in PORTES:
            if porte["rect"].colliderect(joueur):
                salle_actuelle = porte["salle"]
                etat = "salle"

        # ---------- AFFICHAGE ----------
        if etat == "couloir":
            fenetre.fill((10, 10, 10))
            pygame.draw.rect(fenetre, (80, 80, 80), COULOIR, border_radius=16)
            pygame.draw.rect(fenetre, (30, 30, 30), COULOIR, 6, border_radius=16)

            for porte in PORTES:
                pygame.draw.rect(fenetre, (150, 30, 30), porte["rect"], border_radius=8)

            fenetre.blit(joueur_image, joueur)

        elif etat == "salle":
            data = salle.SALLES[salle_actuelle]
            fenetre.blit(data["image"], (0, 0))
            data["action"](fenetre)
            RETOUR.afficher(fenetre)

        # Affichage du bouton quitter
        QUITTER.afficher(fenetre)

        pygame.display.update()
        horloge.tick(FPS)