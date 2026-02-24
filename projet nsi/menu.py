import pygame
import settings
import credit
import play3
import bouton
import config
from bouton import B
from random import randint

pygame.init()
fenetre = pygame.display.set_mode((1600, 900))
font = pygame.font.SysFont('Arial', 25)
horloge = pygame.time.Clock()
joueur = pygame.image.load("veFace.png")
joueur1 =joueur
joueur2=joueur
joueur3=joueur
joueur4=joueur
joueur5 =joueur
joueur6 =joueur
joueur7 =joueur
joueur8 =joueur
joueur9 =joueur
x,y=randint(1600,3200),randint(0,800)
a,b=randint(600,3200),randint(-500,0)
i,j=randint(600,3200),randint(-500,0)
e,f=randint(600,3200),randint(-500,0)
n,m=randint(600,3200),randint(-500,0)
o,p=randint(600,3200),randint(-500,0)
q,d=randint(600,3200),randint(-500,0)
w,z=randint(600,3200),randint(-500,0)
r,t=randint(600,3200),randint(-500,0)
g,h=randint(600,3200),randint(-500,0)
def pluie(x, y):
    # Sort par le bas
    if y >= 900:
        return randint(600,3200), randint(-500, 0)

    # Sort par la droite
    elif x >= 1600:
        return randint(600,3200), randint(-500, 0)

    # Mouvement normal (diagonale : bas + gauche)
    else:
        return x - 5, y + 5

# ----- Définition des coordonnées des boutons ----- #
Play=B("PLAY", "White",650, 175, 300, 100)
Settings=B("SETTINGS", "White", 650, 340, 300,100)
Credit=B("CREDITS", "White",650, 490, 300, 100)
Quitter=B("QUITTER", "White",650, 640, 300, 100)


satourne = True
while satourne:
    x, y = pluie(x, y)
    a, b = pluie(a, b)
    i, j = pluie(i, j)
    e, f = pluie(e, f)
    w, z= pluie(w, z)
    r, t = pluie(r, t)
    n, m = pluie(n, m)
    q, d = pluie(q, d)
    o, p = pluie(o, p)
    g, h = pluie(g, h)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            satourne = False
        if Play.click(event):
            play3.run_play()
        if Settings.click(event):
            settings.run_settings()
        if Credit.click(event):
            credit.run_credit()
        if Quitter.click(event):
            satourne = False

    # ----- Affichage menu ----- #
    fenetre.fill(config.couleur)
    fenetre.blit(joueur,(x,y))
    fenetre.blit(joueur1,(g,h))
    fenetre.blit(joueur2,(a,b))
    fenetre.blit(joueur3,(i,j))
    fenetre.blit(joueur4,(e,f))
    fenetre.blit(joueur5,(n,m))
    fenetre.blit(joueur6,(o,p))
    fenetre.blit(joueur7,(r,t))
    fenetre.blit(joueur8,(w,z))
    fenetre.blit(joueur9,(q,d))
    Play.afficher(fenetre)
    Settings.afficher(fenetre)
    Credit.afficher(fenetre)
    Quitter.afficher(fenetre)
    pygame.display.update()
    horloge.tick(60)

pygame.quit()
