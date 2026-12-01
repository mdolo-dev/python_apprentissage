def frequence (mot_compte):
    compteur={}
    for lettre in mot_compte:
        compteur [lettre]= compteur.get(lettre,0)+1
    return compteur

def maximum (liste):
    compteur= liste [0]
    for element in (liste):
        if element>compteur:
            compteur=element
    return compteur 


if __name__ == "__main__":
   mot_compte= input('Entrer un mot')
   print (f'frequence',frequence(mot_compte))
   liste=input('entrer votre liste:')
   print (f'le maximum est ',maximum(liste))

