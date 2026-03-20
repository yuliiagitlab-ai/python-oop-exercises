#1
class Fleur:
    def __init__(self):
    # propriété
    # couleur, x, y
    # niveau de soif
        self.x,self.y = 0,0
        self.couleur  = ""
        self.niveau_soif = 5

ma_tulipe = Fleur()
ma_tulipe.couleur = "Rose"
print(ma_tulipe.x, ma_tulipe.y, ma_tulipe.couleur, ma_tulipe.niveau_soif )

#2
class Fleur:
    def __init__(self,couleur, niveau_soif, x=0,y=0):
        self.x,self.y = x,y
        self.couleur  = couleur
        self.niveau_soif = niveau_soif

    #methode
    def remplir(self):
        if self.niveau_soif < 4:
            self.niveau_soif = 5


ma_tulipe = Fleur("Rose", 3, 2, 3)
ma_tulipe.couleur = "rouge"
ma_tulipe.remplir()
print(ma_tulipe.x, ma_tulipe.y, ma_tulipe.couleur, ma_tulipe.niveau_soif )
ma_rose = Fleur("rose",0)
print(ma_rose.x, ma_rose.y, ma_rose.couleur, ma_rose.niveau_soif )


class Fleur:
    def __init__(self,couleur, niveau_soif, temperature=36, x=0,y=0):
        self.x,self.y = x,y
        self.couleur  = couleur
        self.niveau_soif = niveau_soif
        self.temperature = temperature

    #methode
    def remplir(self):
        if self.niveau_soif < 4:
            self.niveau_soif = 5

#3
class Tulipe(Fleur):
    def __init__(self):
        super().__init__(couleur = "Rouge",niveau_soif=4)

class Fraisia(Fleur):
    def __init__(self, descr=""):
        super().__init__(couleur = "Blanche", niveau_soif= 4)
        self.descr = "Les chats n'aiment pas les fraisias"

    def remplir(self):
        if self.niveau_soif < 6:
            self.niveau_soif = 5

    def chasser_le_chat(self):
        pass

ma_tulipe = Tulipe()
ma_tulipe.remplir()
print(ma_tulipe.x, ma_tulipe.y, ma_tulipe.couleur,ma_tulipe.temperature, ma_tulipe.niveau_soif)
mon_fraisia = Fraisia()
mon_fraisia.remplir()
print(mon_fraisia.x, mon_fraisia.y, mon_fraisia.couleur,mon_fraisia.temperature, mon_fraisia.niveau_soif, mon_fraisia.descr)
