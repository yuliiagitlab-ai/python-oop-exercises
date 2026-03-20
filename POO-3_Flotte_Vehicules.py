# Exercises OBJETS

# Exercice 3 : La Flotte de Véhicules (Niveau : Avancé / Héritage)

"""Objectif : Utiliser l'héritage pour spécialiser des comportements.

Énoncé :
1. Classe de base Vehicule : Propriétés marque et carburant (100). 
Méthode deplacer() qui consomme 10 unités de carburant.
2. Classe Voiture (hérite de Vehicule) : Pas de changement, elle utilise la méthode par défaut.
3. Classe Avion (hérite de Vehicule) : Réécrivez (Override) la méthode deplacer(). 
Un avion consomme 50 unités de carburant par déplacement et affiche "Je vole !".

Le test :
Créez une liste contenant une Voiture et un Avion. Faites une boucle for sur cette liste et
appelez .deplacer() pour chaque véhicule. Observez comment le carburant baisse
différemment (Polymorphisme). """

class Vehicule:
    def __init__(self, marque, carburant):
        self.marque = marque
        self.carburant = carburant
    
    def deplacer(self):
        self.carburant -= 10
        print("je me deplace")
        
class Voiture(Vehicule):
    def __init__(self, marque, carburant):
        super().__init__(marque, carburant)

class Avion(Vehicule):
    def __init__(self, marque, carburant):
        super().__init__(marque, carburant)
    
    def deplacer(self):
        self.carburant -= 50
        print("Je vole !")

voiture = Voiture("ford", 100)
avion = Avion("airbus", 500)

vehicules = [voiture, avion]

i=0
for vehicule in vehicules:
    vehicule.deplacer()
    i=i+1
    print(i)