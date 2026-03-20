# Exercises OBJETS

# Gestionnaire de Flotte "Hangar-77"

""" L'objectif:
Vous devez créer un programme qui gère un hangar contenant plusieurs vaisseaux spatiaux.
Chaque vaisseau a sa propre vie, son carburant et son état mécanique. L'intérêt ici est de voir
comment une seule classe peut piloter plusieurs entités de manière indépendante.

1. La Classe Vaisseau
Vous devez définir une classe nommée Vaisseau.

Les Propriétés (dans __init__) :
● nom (str) : Reçu en paramètre.
● modele (str) : Reçu en paramètre.
● carburant (int) : Fixé à 100 par défaut à la création.
● etat_moteur (int) : Fixé à 100 par défaut (représente le % de santé du moteur).

Les Méthodes :
1. afficher_infos(self) : Affiche le nom, le modèle, le niveau de carburant et l'état du moteur.
2. reparer(self) : Remet l'attribut etat_moteur à 100. Affiche un message de succès.
3. faire_le_plein(self) : Remet l'attribut carburant à 100.
4. voyager(self, distance) :
○ Consomme autant de carburant que la distance indiquée.
○ Réduit l'attribut etat_moteur de la moitié de la distance (ex: distance 20 -> moteur -10).

○ Attention : Si le carburant est insuffisant ou si le moteur est à 0, le voyage est
impossible.

2. Initialisation de la Flotte

En dehors de la classe, vous devez créer trois objets distincts et les stocker dans une liste :
● v1 : Nom "Faucon", Modèle "Cargo"
● v2 : Nom "X-Wing", Modèle "Chasseur"
● v3 : Nom "Enterprise", Modèle "Explorateur"
● Variable de liste : ma_flotte = [v1, v2, v3]

3. Le Menu de Gestion

Créez 2 boucles while True imbriquée, qui fonctionne donc en deux étapes :
1. Sélection du vaisseau : Demande à l'utilisateur quel vaisseau il veut piloter (1, 2 ou 3).
2. Action : Une fois le vaisseau choisi, proposez un sous-menu :
○ (a) Voir l'état
○ (b) Voyager (demander la distance)
○ (c) Faire le plein
○ (d) Réparer le moteur
○ (e) Changer de vaisseau (retour au menu principal) (break sort du while imbriqué) """


def afficher_etat(x,y,z):
        print(f"\nApres un voyage de {x} km: ")
        print(f"le carburant reste: {y} L")
        print(f"l'etat de moteure: {z} %")


class Vaisseau:
    def __init__(self, nom, modele):
        self.nom = nom
        self.modele = modele
        self.carburant = 100
        self.etat_moteur = 100

    def afficher_infos(self):
        print("\n----Vaisseau----")
        print(f"Nom: {self.nom}")
        print(f"Modele: {self.modele}")
        print(f"Carburant: {self.carburant}")
        print(f"Etat de moteur: {self.etat_moteur}")

    def reparer(self):
        self.etat_moteur = 100
        print("\nRéparation du vaisseau :")
        print(f"Vous etes repare. L'etat de motor: {self.etat_moteur} % ")

    def faire_le_plein(self):
        self.carburant = 100
        print("\nPlein de carburant du vaisseau :")
        print(f"Vous etes rempli. \nLe carburant: {self.carburant} L")

    def voyager(self):

        while True:
            try:
                distance = float(input("\nVoyager a quelle distance: "))
                if distance < 0:
                    continue 
                break
            except ValueError:
                print("Il faut saisir distance correct!")
            
        print(f"\nVoyage a {distance} km: ")
    
        if self.carburant >= distance and self.etat_moteur >= distance/2:
            self.carburant -= distance
            self.etat_moteur -= distance/2
            afficher_etat(distance, self.carburant, self.etat_moteur)
        
        else:
            print("Le voyage est impossible.")


v1= Vaisseau("Faucon", "Cargo")
v2 = Vaisseau("X-Wing", "Chasseur")
v3= Vaisseau("Enterprise", "Explorateur")

ma_flotte = [v1, v2, v3]


while True:
    userInput = int(input("\nChoisissez votre vaisseau (1 / 2 / 3)\nOu tapez 0 pour quitter: "))   
    if userInput == 1 or userInput == 2 or userInput == 3:
        print("\n--------MENU---------")
        print("(a) Voir l'état")
        print("(b) Voyager") 
        print("(c) Faire le plein")
        print("(d) Réparer le moteur")
        print("(e) Changer de vaisseau (retour au menu principal)")
        while True: 
            userchoix = input("---------------------\nChoisissez:\n(a - l'état / b - voyager / c - remplir / d - reparer / e - changer): ")
            if userchoix == "a" or userchoix == "b" or userchoix == "c" or userchoix == "d" or userchoix == "e":
                vaisseau = userInput-1
                if userchoix == "a":
                    ma_flotte[vaisseau].afficher_infos() 
                if userchoix == "b":
                    ma_flotte[vaisseau].voyager()
                if userchoix == "c":
                    ma_flotte[vaisseau].faire_le_plein()
                if userchoix == "d": 
                    ma_flotte[vaisseau].reparer()
                if userchoix == "e":
                    break
            else:
                print("Choix invalide, essayez encore.")
    elif userInput == 0:
        print("\nVous avez quitté!\nAu revoir!")
        break
    else:
        print("Choix invalide, essayez encore.")






