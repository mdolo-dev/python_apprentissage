def frequence (mot_compte):
    compteur={}
    for lettre in mot_compte:
        compteur [lettre]= compteur.get(lettre,0)+1
    return compteur

def maximum(liste):
   if len(liste) == 0:
      return None
   else:
        plus_grand = liste[0]
        for element in liste:
              if element > plus_grand:
                  plus_grand = element
        return plus_grand
      
    

if __name__ == "__main__":
   assert frequence('Mamadou') == {'M':1, 'a':2, 'm':1,'d':1, 'o':1, 'u':1}
   assert maximum([1, 2, 3, 4, 5]) == 5
   assert frequence('')=={}
   assert maximum([])==None
   mot_compte= input('Entrer un mot: ')
   print (f'frequence',frequence(mot_compte))


   liste_1=input('entrer votre liste: ')
   liste_1=liste_1.split(',')
   liste =[]
   for element in liste_1:
    liste.append(float(element))
   print (f'le maximum est ',maximum(liste))

