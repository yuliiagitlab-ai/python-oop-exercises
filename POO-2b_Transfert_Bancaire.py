# Exercises OBJETS

# Exercice 2.b : Le Transfert Bancaire (Niveau : Intermédiaire)
""" Objectif : Manipulation d'objets entre eux. C'est le "jumeau" du Duel de Robots, mais avec une
logique de transaction (don et réception).

Énoncé :
Créez une classe Compte.
1. Initialisation : Un titulaire et un solde.
2. Méthode virement_vers(destinataire, montant) :
○ Vérifie si le solde est suffisant.
○ Si oui : retire le montant du compte actuel et l'ajoute au solde de l'objet destinataire.
○ Affiche un message de succès ou d'erreur.

Le défi :
Créez deux comptes : "Alice" (100€) et "Bob" (50€). Alice doit envoyer 30€ à Bob. Affichez les
soldes finaux pour vérifier que l'argent n'a pas disparu mais a bien été déplacé. """

class Compte:
    def __init__(self, nom, solde):
        self.nom = nom
        self.solde = solde
    
    def virement_vers(self, destinataire, montant):
        self.solde -= montant
        destinataire.solde += montant
        if self.solde < montant:
            print("Votre solde est insuffisant")

compte1 = Compte("Alice", 100)
compte2 = Compte("Bob", 50)


compte1.virement_vers(compte2, 30)
print(f"Alice: {compte1.solde} €")
print(f"Bob: {compte2.solde} €")
