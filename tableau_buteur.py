from rich.table import Table
from rich.console import Console

buteurs = {'joueur A':15,
           'joueur B':10,
           'joueur C':5,
              'joueur D':20,
                'joueur E':8}

def afficher_classement(buteurs):
    console = Console()
    Table = Table(title="Tableau des buteurs")
    Table.add_column("joueur")
    Table.add_column("buts")

    for i in (buteurs):
         if buteurs[i] == max(buteurs.values()): 
             Table.add_row(i,str(buteurs[i]))
            del buteurs[i]
console.print(Table)
     

if __name__=="__main__":
    print (afficher_classement(buteurs))

