from fichier_commande import Commande
from fichier_livreur import Livreur
from fichier_ReseauRoutier import ReseauRoutier
from fichier_gestion_commande import GestionCommandes
from fichier_gestion_livreur import GestionLivreurs
import tkinter as tk

from interface import InterfaceApplication


reseau = ReseauRoutier()
gestion_commandes = GestionCommandes(reseau)
gestion_livreurs = GestionLivreurs(reseau)

reseau.ajouter_lieu("Entrepot")
reseau.ajouter_lieu("A")
reseau.ajouter_lieu("B")
reseau.ajouter_lieu("C")
reseau.ajouter_route("Entrepot", "A", 5)
reseau.ajouter_route("A", "B", 3)
reseau.ajouter_route("B", "C", 4)
reseau.ajouter_route("Entrepot", "C", 7)

gestion_livreurs.ajouter_livreur(1)
gestion_livreurs.ajouter_livreur(2)
gestion_commandes.ajouter_commande(1, "A")
gestion_commandes.ajouter_commande(2, "C")
gestion_commandes.ajouter_commande(3, "B")


root = tk.Tk()
app = InterfaceApplication(root, gestion_commandes,gestion_livreurs, reseau)
root.mainloop()