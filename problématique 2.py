class plats:
    def __init__(self,nom,prix_vente,temps_prepa,ingrédients,commande):
        self.nom=nom
        self.prix_vente=prix_vente
        self.temps_prepa=temps_prepa
        self.__ingrédients=ingrédients
        self.__commande=commande
    @property
    def commande(self):
            return self.__commande
    def commander(self):
        self.__commande+=1
    def afficher(self):
        print("Nom :", self.nom)
        print("Prix :", self.prix_vente)
        print("Temps :", self.temps_prepa)
        print("Nombre de commandes :", self.__commande)
       


class platsfroids(plats):
    def __init__(self, nom, prix_vente, temps_prepa, ingrédients, commande,temperature,liste_allérgenes):
        super().__init__(nom, prix_vente, temps_prepa, ingrédients, commande)
        self.temperature=temperature
        self.liste_allérgenes=liste_allérgenes
    @property
    def temperature(self):
        return self.__temperature
    @temperature.setter
    def temperature(self,temp):
        if 0<=temp<=5:
            self.__temperature=temp
        else:
            raise ValueError("la temperature n'est pas réglée")
    def servir(self):
        if 0 <= self.temperature <= 5:
            print("Plat froid prêt à servir")

    def afficher(self):
        super().afficher()
        print("Température :", self.temperature)
        print("Allergènes :", self.liste_allérgenes)


class platschauds(plats):
    def  __init__(self, nom, prix_vente, temps_prepa, ingrédients, commande,nv_epices,sauces):
        super().__init__(nom, prix_vente, temps_prepa, ingrédients, commande)
        self.nv_epices = nv_epices
        self.sauces=sauces
    @property
    def nv_epices(self):
        return self.__nv_epices
    @nv_epices.setter
    def nv_epices(self,valeur):
        if 1<=valeur<=5:
            self.__nv_epices=valeur
        else:
            raise ValueError("vous devez verifier")
    def afficher(self):
        super().afficher()
        print("Niveau d'épices :", self.nv_epices)
        print("Sauces :", self.sauces)

pf = platsfroids("Sushi", 300, 60, ["Riz", "Poisson"], 0, 3, ["Noix", "Lait"])

pc = platschauds("Tajine", 150, 45, ["Viande"], 0, 3, ["Sauce tomate", "Sauce piquante"])

menu = [pf, pc]

pf.commander()
pf.commander()
pc.commander()
total = 0
for plat in menu:
    plat.afficher()
    total += plat.prix_vente * plat.commande
print("Total gagné :", total, "DH")