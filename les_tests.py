from focntion import maximum


def points_equipes ( victoire, nul, defaite=0):
    points=victoire*3+nul*1+defaite*0
    return (points)

if __name__ == "__main__": 
   print (points_equipes(10,3))

def les_joueurs (buteurs):
    minimum= min(buteurs, key=buteurs.get)
    maximum= max(buteurs, key=buteurs.get)
    return (minimum, maximum)



if __name__ == "__main__":
    buteurs={"Messi": 40, "Ronaldo": 46, "Mbappe": 29, "Neymar": 35, "Lewandowski": 15, "Salah": 5}
    pire_joueur, meilleur_joueurs = les_joueurs(buteurs)
    print(f"Le pire joueur est {pire_joueur} et le meilleur est {meilleur_joueurs}")
    assert points_equipes(10, 3) == 33