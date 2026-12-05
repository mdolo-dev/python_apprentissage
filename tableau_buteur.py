from rich.console import Console
from rich.table import Table

buteurs = {
    "joueur A": 15,
    "joueur B": 10,
    "joueur C": 5,
    "joueur D": 20,
    "joueur E": 8,
}


def afficher_classement(donnees):
    # On fait une copie pour ne pas abîmer le dictionnaire original
    restants = dict(donnees)
    tries = []

    # Tant qu'il reste des joueurs, on cherche le maximum actuel
    while len(restants) > 0:
        meilleur_joueur = None
        meilleur_score = None

        for joueur, buts in restants.items():
            if meilleur_score is None or buts > meilleur_score:
                meilleur_score = buts
                meilleur_joueur = joueur

        tries.append((meilleur_joueur, meilleur_score))
        del restants[meilleur_joueur]

    console = Console()
    tableau = Table(title="Tableau des buteurs")
    tableau.add_column("Joueur")
    tableau.add_column("Buts")

    for joueur, buts in tries:
        tableau.add_row(joueur, str(buts))

    console.print(tableau)


if __name__ == "__main__":
    afficher_classement(buteurs)