def diviser(a,b):
     try:
          resultat = a/b
     except TypeError:
          print("Erreur : Vous devez entrer un chiffre.")
          return None
     except ZeroDivisionError:
          print("Erreur : Vous ne pouvez pas diviser par 0")
          return None
     except Exception as e:
          print(f"Erreur inattendue : {e}")
          return None
     else:
          print(f"Division reussie : {resultat}")
          return resultat
print(diviser(10,2))
print(diviser(10,"deux"))
print(diviser(10,0))