from rich.console import Console
from rich.table import Table

Joueurs = { 'joueur A':12, 
           'joueur B':15,
           'joueur C':18,
           'joueur D':20,
           'joueur E':25,} 

def Tableau_buteur (donnees):
    console=Console()
    table=Table(title='Classement des buteurs')
    table.add_column('Joueurs')
    table.add_column('buts')
    deja_place=[]
    restant=[]
    classement=[]
    while len(deja_place) < len(donnees) :
        restant=[joueur for joueur in donnees if joueur not in deja_place ]
        meilleur_buteur=max(restant, key=lambda joueur: donnees[joueur])
        meilleur_score = donnees[meilleur_buteur]
        deja_place.append(meilleur_buteur)
        classement.append(meilleur_buteur)

        table.add_row(meilleur_buteur, str(meilleur_score))
    console.print(table)
    return(classement)


def top_3 (donnees):
    console=Console()
    table=Table(title='Le top 3')
    table.add_column('joueurs')
    table.add_column('buts')
    classement=[]
    restant=[]
    deja_place=[]
    if len(donnees) < 3:
        console.print("Il n'y a pas assez de joueurs pour établir un top 3.")
    else:
        while len(classement) < 3:
             restant=[joueur for joueur in donnees if joueur not in deja_place]
             Joueur_placé=max(restant, key=lambda joueur: donnees[joueur])
             deja_place.append(Joueur_placé)
             but_du_joueur=donnees[Joueur_placé]
             classement.append(Joueur_placé)


             table.add_row(Joueur_placé, str(but_du_joueur))
    console.print(table)
    return(classement)


          
if __name__== '__main__':
    Tableau_buteur(Joueurs)
    resultat_top_3 = top_3(Joueurs)
    assert resultat_top_3 == ["joueur E", "joueur D", "joueur C"]
    assert top_3(Joueurs) == ["joueur E", "joueur D", "joueur C"]
    

                


              



