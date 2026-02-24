from random import randint

from pygame import*

class Personnage:
    
    def __init__(self, nom):
        """condition  :
        force and defense > 0"""
        self.nom=nom
        self.force=randint(10,20)
        self.defense=randint(75,100)
        self.mana=randint(50,125)
        self.potionS=randint(0,2)
        print("force de", self.nom, ":",self.force)
        print("defense de",self.nom,":",self.defense)
        print("mana de",self.nom,":",self.mana)
        print(self.potionS,"potionS en stock")
        
    def info(self, adv):
        """voir les stat des personnages"""
        print("force de", self.nom, ":",self.force)
        print("defense de",self.nom,":",self.defense)
        print("mana de",self.nom,":",self.mana)
        print("force de", adv.nom, ":",adv.force)
        print("defense de",adv.nom,":",adv.defense)
        print("mana de",adv.nom,":",adv.mana)
    
    def attaque(self, adv):
        """attaque l'adversaire (force = degats)"""
        a=randint(1,10)
        b=randint(1,10)
        if b<=1 and a>2:
            adv.defense-=(self.force*2)
            print("COUP CRITIQUE",adv.nom,"subit",self.force*2,"dégats par",self.nom)
            return print("defense restante de",adv.nom,  ":",adv.defense)
        elif a<=2 and b>1:
            return print(adv.nom,"bloque l'attaque de", self.nom)
        else:
            adv.defense-=(self.force)
            print(adv.nom, "subit", self.force, "dégats par", self.nom)
            return print("defense restante de",adv.nom,  ":",adv.defense)
        
    def bde(self, adv):
        """envoie une boule d'energie sur l'adversere"""
        b=25
        if self.mana>=50:
            adv.defense-=b
            self.mana-=50
            print(self.nom,"envoie une boule d'energie sur",adv.nom,"qui subit",b,"dégats (mana restant de",self.nom,":",self.mana,")")
            return print("défense restante de",adv.nom,":",adv.defense)
        else: print("pas assez de mana")
        
    def soin(self):
        """boire une potion de soin"""
        if self.potionS>0:
            self.defense+=15
            (self.nom,"se soigne 15 pv(",self.potionS,"potionS restantes")
        else : "pas de potionS en stock"

# button_surface = pygame.Surface((200, 80))
# button_surface.fill(0,0,0)
# text_rect = text_quitter.get_rect(center=(100, 40)) # Center text on button
# button_surface.blit(text_quitter, text_rect)
    def play():
        p=str(input("créé personnage 1:"))
        pp=str(input("créé personnage 2:"))
        P1=Personnage(p)
        P2=Personnage(pp)
        while (P1.defense or P2.defense)>0:
            a=str(input("(info/attaque/bde/soin) quelle action voulez vous faire ? :"))
            if a=="attaque":
                print(P1.attaque(P2))
            elif a=="bde":
                print(P1.bde(P2))
            elif a=="info":
                print(P1.info(P2))
            elif a=="soin":
                print(P1.soin())
            else : print("ACTION INEXISTANTE")
        return print(self.nom,"gagne par KO")
    
print(Personnage.play())