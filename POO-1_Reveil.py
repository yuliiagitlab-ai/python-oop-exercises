# Exercises OBJETS

# Exercice 1 : Le Réveil Connecté

"""
Objectif : Créer une classe simple, manipuler self et les méthodes de base.

Énoncé :
Créez une classe Reveil.
1. Propriétés : heure_actuelle (int) et heure_alarme (int).
2. Méthode regler_alarme(nouvelle_heure) : Modifie l'heure de l'alarme.
3. Méthode afficher_heure() : Affiche l'heure et ajoute "DING DING DING !" si l'heure
actuelle correspond à l'heure de l'alarme.

Le test :
Créez un objet mon_reveil réglé à 7h. Réglez l'alarme à 8h. Simulez le passage du temps en
changeant l'heure à 8h et appelez afficher_heure()."""

class Reveil:
    def __init__(self, heure_actuelle, heure_alarme):
        self.heure_actuelle = heure_actuelle
        self.alarme = heure_alarme
    

    def regler_alarme(self, nouvelle_heure):
        self.alarme = nouvelle_heure


    def afficher_heure(self):
        print(f"Il est {self.heure_actuelle}h")

        if self.heure_actuelle == self.alarme:
            print("DING DING DING !")

# Le test:
            
mon_reveil = Reveil(7, 7)
mon_reveil.regler_alarme(8)
mon_reveil.heure_actuelle = 8
mon_reveil.afficher_heure()