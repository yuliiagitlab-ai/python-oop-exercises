# fonction
def trompette():
    return()

#class pédagogique
class operation:
    def __init__(self, a, b):
        self.a = a
        self.b = b
        # proprité de class
        self.resultat = None
        self.nombre = 2

    # methode de class
    def addition(self):
        # gestion d'erreur
        try:
            self.resultat = int(self.a) + int(self.b)
            return(0)
        except:
            return(-1)

    def multiplication(self):
        try:
            self.resultat = int(self.a) * int(self.b)
            return (0)
        except:
            return(-1)

mon_chat = operation(2,"a")

retour = mon_chat.addition()
print(retour)

print(mon_chat.resultat)