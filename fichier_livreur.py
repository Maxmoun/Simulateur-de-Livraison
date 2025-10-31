from fichier_commande import Commande
class Livreur:
    def __init__(self, id_livreur):
        self.id_livreur = id_livreur
        self.statut = "Disponible"
        self.commande_actuelle = None
        self.distance_parcourue = 0  


    def __str__(self):
        return f"Livreur {self.id_livreur} - {self.statut}"

    def prendre_commande(self, commande):
        """Attribue une commande au livreur et met a  jour son statut."""
        self.commande_actuelle = commande
        commande.statut = "En livraison"
        self.distance_parcourue = 0  
        self.statut = "En livraison"
        print(f"Le Livreur {self.id_livreur} prend la {commande}")

    def livrer_commande(self):
        """Marque la commande comme liveur et libre le livreur."""
        if self.commande_actuelle:
            self.commande_actuelle.statut = "Livree"
            print(f" {self.commande_actuelle} a ete livré par le livreur {self.id_livreur}")
            self.commande_actuelle = None
            self.statut = "Disponible"
            self.distance_parcourue = 0  
