class equipement:
    def __init__(self,nom,marque,etat,nbr_total):
        self.nom=nom
        self.marque=marque
        self.etat=etat
        self.__nbr_total=nbr_total
    @property
    def nbr_total(self):
     return  self.__nbr_total
    def totale(self):
     self.__nbr_total+=1
    def afficher(self):
     print("nom: ",self.nom)
     print("marque: ",self.marque)
     print("etat: ",self.etat)
    

class électriques(equipement):
    def __init__(self, nom, marque, etat, nbr_total,nv_batterie):
        super().__init__(nom, marque, etat, nbr_total)
        self.nv_batterie=nv_batterie
    @property
    def nv_batterie(self):
        return self.__nv_batterie
    @nv_batterie.setter
    def nv_batterie(self,valeur):
        if 0<=valeur<=100:
            self.__nv_batterie=valeur
        else:
            raise ValueError("nv de batterie est invalide")
    
    def afficher(self):
        super().afficher()
        print("nv_batterie :", self.nv_batterie)
        


class sportifs(equipement):
    def __init__(self, nom, marque, etat, nbr_total,nv_difficulté,accesoires):
        super().__init__(nom, marque, etat, nbr_total)
        self.nv_difficulté=nv_difficulté
        self.accesoires=accesoires
    @property
    def nv_difficulté(self):
        return self.__nv_difficulté
    @nv_difficulté.setter
    def nv_difficulté(self,valeur):
        if 1<=valeur<=5:
         self.__nv_difficulté = valeur
        else:
         raise ValueError("nv de difiiculté est invalide")
    def afficher(self):
        super().afficher()
        print("nv_difficulté :", self.nv_difficulté)
        print("accesoisres : ",self.accesoires)

b1=électriques("rania","addidas","bon",5,65)
d1=sportifs("rania","addidas","bon",4,3,["gants","chaussures"])
menu = [b1, d1]


b1.totale()
b1.totale()
d1.totale()


total = 0

for equip in menu:
    equip.afficher()
    total += equip.nbr_total
    print("----------------")

print("Total des utilisations :", total)



                