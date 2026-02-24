import pygame

pygame.init()

class B:
    
    def __init__(self, texte,couleur, x, y, l, h):
        self.texte=texte
        self.l=l
        self.h=h
        self.x=x
        self.y=y
        self.font = pygame.font.SysFont('Arial', 25)
        self.mouse_x, self.mouse_y = pygame.mouse.get_pos()
        self.couleur = couleur
    def afficher(self,fenetre):
        pygame.draw.rect(fenetre, self.couleur, [self.x, self.y, self.l, self.h])
        text_surface = self.font.render(self.texte, True, (0, 0, 0))
        text_rect = text_surface.get_rect(center=(self.x + self.l/2, self.y + self.h/2))
        fenetre.blit(text_surface, text_rect)
        
    def click(self,event):
            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse_x, mouse_y = pygame.mouse.get_pos()
                if (self.x <= mouse_x <= self.x + self.l and self.y <= mouse_y <= self.y + self.h):
                    return True
        
        
