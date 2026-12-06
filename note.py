Note=[13,12,16,9,13,20,18]

with open("Note.txt", 'w', encoding="utf-8") as test:
    for element in Note:
        test.write(f'{element}\n')

    
with open("Note.txt", 'r', encoding="utf-8") as test:
    relevé=[]
    for ligne in test:
        ligne=ligne.strip()
        if ligne != " ":
             ligne=float(ligne)
             relevé.append(ligne)

def moyenne(relevé):
    somme=0
    nbre=0
    if len(relevé) >= 1:
        for element in relevé:
            somme=somme+element
            nbre=nbre+1
        moy=somme/nbre
        return (moy)
    else:
        return ("Pas de note")


print (moyenne(relevé))