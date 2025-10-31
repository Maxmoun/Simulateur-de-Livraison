import queue 
class Commande:
    def __init__(self, id_commande, adresse):
        self.id_commande = id_commande
        self.adresse = adresse
        self.statut = "En attente"

    def __str__(self): 
        return f"Commande {self.id_commande} - {self.adresse} [{self.statut}]"
