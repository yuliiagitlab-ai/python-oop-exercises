# Exercises OBJETS

# Exercice 2 : Duel de Robots (Niveau : Intermédiaire)

"""Objectif : Faire interagir deux instances d'une même classe.

Énoncé :
Créez une classe Robot.
1. Initialisation : Chaque robot a un nom et un niveau de coque (100 par défaut).
2. Méthode subir_degats(montant) : Réduit la coque. Si la coque tombe à 0, affiche "[Nom] est détruit !".
3. Méthode tirer_sur(autre_robot) : Inflige 20 points de dégâts à l'autre robot.

Le défi :
Créez deux robots : R2D2 et C3PO. Faites-les se tirer dessus dans une boucle while jusqu'à ce
que l'un des deux soit détruit. """

class Robot:
    def __init__(self, nom):
        self.nom = nom
        self.coque = 100
    
    def subir_degats(self, montant):
        self.coque -= montant
        # Si la coque tombe à 0, affiche "[Nom] est détruit !".
        if self.coque <= 0:
            print(f"{self.nom} est détruit !")
    
    def tirer_sur(self, autre_robot):
        print(f"{self.nom} tire sur {autre_robot.nom}")
        autre_robot.subir_degats(20) 

robo1 = Robot("R2D2")
robo2 = Robot("C3PO")

while robo1.coque > 0 and robo2.coque>0:
    if robo1.coque > 0:
        robo1.tirer_sur(robo2)
    if robo2.coque > 0:
        robo2.tirer_sur(robo1)

print("\nFIN\n")



# Variant 2

class Robot2:
    def __init__(self, force):
        self.force = force

    def attaquer(self, nom):
        nom.force = nom.force - 1

R2D2 = Robot2(10)
C3PO = Robot2(10)

R2D2.attaquer(C3PO)
print("R2D2 attaque")
print(f"R2D2 : {R2D2.force}")
print(f"C3PO : {C3PO.force}")
R2D2.attaquer(C3PO)
print("R2D2 attaque")
print(f"R2D2 : {R2D2.force}")
print(f"C3PO : {C3PO.force}")
C3PO.attaquer(R2D2)
print("C3PO attaque")
print(f"R2D2 : {R2D2.force}")
print(f"C3PO : {C3PO.force}")

print("\nFIN v2\n")



