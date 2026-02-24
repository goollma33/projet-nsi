import pygame
from random import randint

pygame.init()

# ---------------- CONFIG ----------------
WIDTH, HEIGHT = 900, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Jeu de Combat")

font = pygame.font.SysFont("arial", 22)
big_font = pygame.font.SysFont("arial", 36)

WHITE = (255,255,255)
BLACK = (0,0,0)
RED = (200,0,0)
GREEN = (0,200,0)
BLUE = (0,0,200)
GRAY = (180,180,180)

clock = pygame.time.Clock()

# ---------------- CLASSE PERSONNAGE ----------------
class Personnage:
    def __init__(self, nom):
        self.nom = nom
        self.force = randint(10,20)
        self.max_defense = randint(90,110)
        self.defense = self.max_defense
        self.max_mana = randint(80,120)
        self.mana = self.max_mana
        self.potionS = randint(1,3)

    def attaque(self, adv):
        degats = self.force
        adv.defense -= degats
        adv.defense = max(0, adv.defense)
        return f"{self.nom} attaque ! -{degats} PV"

    def bde(self, adv):
        if self.mana >= 40:
            degats = 30
            adv.defense -= degats
            adv.defense = max(0, adv.defense)
            self.mana -= 40
            return f"Boule d'énergie ! -{degats} PV"
        return "Pas assez de mana !"

    def soin(self):
        if self.potionS > 0:
            soin = 20
            self.defense += soin
            self.defense = min(self.max_defense, self.defense)
            self.potionS -= 1
            return f"Soin +{soin} PV"
        return "Plus de potion !"

    def est_vivant(self):
        return self.defense > 0


# ---------------- CLASSE BOUTON ----------------
class Button:
    def __init__(self, x, y, w, h, text, color):
        self.rect = pygame.Rect(x,y,w,h)
        self.text = text
        self.color = color

    def draw(self):
        pygame.draw.rect(screen, self.color, self.rect, border_radius=8)
        txt = font.render(self.text, True, WHITE)
        screen.blit(txt, txt.get_rect(center=self.rect.center))

    def is_clicked(self, pos):
        return self.rect.collidepoint(pos)


# ---------------- BARRE DE VIE ----------------
def draw_bar(x, y, value, max_value, color):
    ratio = value / max_value
    pygame.draw.rect(screen, GRAY, (x,y,200,20))
    pygame.draw.rect(screen, color, (x,y,200*ratio,20))


# ---------------- INITIALISATION ----------------
P1 = Personnage("Joueur 1")
P2 = Personnage("Ordinateur")

message = "Choisis une action"
tour_joueur = True
game_over = False

btn_attaque = Button(100,500,180,60,"Attaque",RED)
btn_bde = Button(350,500,200,60,"Boule d'énergie",BLUE)
btn_soin = Button(650,500,180,60,"Soin",GREEN)

# ---------------- BOUCLE PRINCIPALE ----------------
running = True
while running:
    screen.fill(WHITE)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN and tour_joueur and not game_over:

            if btn_attaque.is_clicked(event.pos):
                message = P1.attaque(P2)
                tour_joueur = False

            elif btn_bde.is_clicked(event.pos):
                message = P1.bde(P2)
                tour_joueur = False

            elif btn_soin.is_clicked(event.pos):
                message = P1.soin()
                tour_joueur = False

    # ----- TOUR ORDINATEUR -----
    if not tour_joueur and not game_over:
        pygame.time.delay(600)

        action = randint(1,3)
        if action == 1:
            message += "\n" + P2.attaque(P1)
        elif action == 2:
            message += "\n" + P2.bde(P1)
        else:
            message += "\n" + P2.soin()

        tour_joueur = True

    # ----- VERIFICATION VICTOIRE -----
    if not P1.est_vivant():
        message = "💀 L'ordinateur gagne !"
        game_over = True

    if not P2.est_vivant():
        message = "🏆 Joueur 1 gagne !"
        game_over = True

    # ---------------- AFFICHAGE ----------------
    titre = big_font.render("Combat Tour par Tour", True, BLACK)
    screen.blit(titre, (250,20))

    # Joueur
    screen.blit(font.render("Joueur 1", True, BLACK), (100,100))
    draw_bar(100,130,P1.defense,P1.max_defense,GREEN)
    draw_bar(100,160,P1.mana,P1.max_mana,BLUE)

    # Ordinateur
    screen.blit(font.render("Ordinateur", True, BLACK), (550,100))
    draw_bar(550,130,P2.defense,P2.max_defense,GREEN)
    draw_bar(550,160,P2.mana,P2.max_mana,BLUE)

    # Message
    y_offset = 300
    for line in message.split("\n"):
        txt = font.render(line, True, BLACK)
        screen.blit(txt, (100, y_offset))
        y_offset += 30

    # Boutons
    if not game_over:
        btn_attaque.draw()
        btn_bde.draw()
        btn_soin.draw()

    pygame.display.flip()
    clock.tick(60)

pygame.quit()