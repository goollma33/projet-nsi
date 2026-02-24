import pygame

def charger_image(nom):
    return pygame.image.load(nom)

# === Actions spécifiques ===

def action_salle1(fenetre):
    font = pygame.font.Font(None, 60)
    texte = font.render("Action spéciale salle 1", True, (255, 255, 255))
    pnj = pygame.image.load("assasino1.png")
    fenetre.blit(pnj,(1000, 300))
    fenetre.blit(texte, (700, 300))

def action_salle2(fenetre):
    font = pygame.font.Font(None, 60)
    texte = font.render("Salle 2 : danger !", True, (255, 0, 0))
    fenetre.blit(texte, (700, 300))

def action_salle3(fenetre):
    pygame.draw.circle(fenetre, (0, 255, 0), (800, 450), 100)

def action_salle4(fenetre):
    font = pygame.font.Font(None, 60)
    texte = font.render("Salle 4 tranquille", True, (0, 200, 255))
    fenetre.blit(texte, (700, 300))

def action_salle5(fenetre):
    font = pygame.font.Font(None, 60)
    texte = font.render("Salle mystère...", True, (255, 255, 0))
    fenetre.blit(texte, (700, 300))


# === Dictionnaire principal ===

SALLES = {
    1: {
        "image": charger_image("map_s1.png"),
        "action": action_salle1
    },
    2: {
        "image": charger_image("map_s1.png"),
        "action": action_salle2
    },
    3: {
        "image": charger_image("map_s1.png"),
        "action": action_salle3
    },
    4: {
        "image": charger_image("map_s1.png"),
        "action": action_salle4
    },
    5: {
        "image": charger_image("map_s1.png"),
        "action": action_salle5
    },
}
