# RAPPEL SUR LES CLASSES

# Des indices pour la Fourmilière

# utilisation de fonction, avec return
x=0;y=0
def deplacer(x,y):
    x=x+1
    y=y+1
    return(x,y)

fourmis=[(1,1),(1,2),(3,2)]
for fourmi in fourmis:
    print(deplacer(fourmi[0],fourmi[1]))

# utilisation de Class
class Fourmi:
    def __init__(self,x,y):
        self.x = x
        self.y = y
    def deplacer(self):
        self.x = self.x + 1
        self.y = self.y + 1
        if self.x < 0:
            return self.x
        return True

class Amazone(Fourmi):
    def __init__(self, x, y):
        super().__init__(x, y)
        self.force = 10

    def attaque(self):
        pass


liste=[(1,1),(1,2),(3,2)]
for i in liste:
    fourmi = Fourmi(i[0],i[1])
    resultat = fourmi.deplacer()
    #fourmi.attaque()
    print(fourmi.x,fourmi.y)
    if resultat != True:
        print("position x: ",resultat)

bezos = Amazone(7,8)
print(bezos.x, bezos.y, "force ", bezos.force)
bezos.attaque()