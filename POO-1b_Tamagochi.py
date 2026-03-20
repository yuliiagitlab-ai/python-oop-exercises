# Exercises OBJETS

# Exercice 1.b : Le Tamagotchi

"""Objectif : Gérer plusieurs propriétés simples et des conditions internes. C'est le "jumeau" de
l'exercice du Réveil, mais avec un aspect plus ludique.

Énoncé :
Créez une classe Tamagotchi.
4. Initialisation : Il possède un nom et un niveau de faim (commence à 50).
5. Méthode manger() : Réduit la faim de 20. La faim ne peut pas descendre en dessous de
0.
6. Méthode dire_etat() :
○ Si la faim est > 80, affiche "[Nom] a très faim ! "
○ Sinon, affiche "[Nom] est content. "

Le test :
Créez un Tamagotchi nommé "Tama". Appelez dire_etat(). Augmentez sa faim manuellement à
90, puis faites-le manger deux fois avant de vérifier son état à nouveau. """

print("\nExercice: Le Tamagotchi\n")

class Tamagotchi:
    def __init__(self, nom):
        self.nom = nom
        self.niveauFaim = 50
    
    def manger(self):
        self.niveauFaim -= 20
        if self.niveauFaim < 0:
            self.niveauFaim = 0

    def dire_etat(self):
        if self.niveauFaim > 80:
            print(f"{self.nom} a très faim!\n")
        else:
            print(f"{self.nom} est contente\n")

# Test

mon_tamagotchi = Tamagotchi("Tama")

mon_tamagotchi.dire_etat()

mon_tamagotchi.niveauFaim = 90

mon_tamagotchi.dire_etat()

mon_tamagotchi.manger()
mon_tamagotchi.manger()

mon_tamagotchi.dire_etat()


