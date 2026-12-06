from rich.console import Console
from rich.table import Table

Joueurs = { 'joueur A':12, 
           'joueur B':15,
           'joueur C':18,
           'joueur D':20,
           'joueur E':25,}

def Tableau_buteur (donnees):
    console=Console()
    able=Table(title='Classement des buteurs')
    able.add_column('Joueurs')
    able.add_column('buts')
    deja_place=[]
    restant=[]
    while len(deja_place) < len(donnees) :
        restant=[joueur for joueur in donnees if joueur not in deja_place ]
        meilleur_buteur=max(restant, key=lambda joueur: donnees[joueur])
        meilleur_score = donnees[meilleur_buteur]
        deja_place.append(meilleur_buteur)

        able.add_row(meilleur_buteur, str(meilleur_score))
    console.print(able)
      

          
if __name__== '__main__':
    Tableau_buteur(Joueurs)

                


              



