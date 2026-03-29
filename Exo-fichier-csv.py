import csv
with open("etudiants.csv", "r", encoding="utf-8") as fichier:
        lecture = csv.DictReader(fichier)
        for ligne in lecture:
              print(f"Nom: {ligne["nom"]} {ligne["prenom"]}, Age: {ligne["age"]}")

nom = "Briscoe"
prénom = "Cliff"
age = 40
with open("etudiants.csv", "a", encoding="utf-8") as nvfichier:
       nvfichier.write (f"{nom},{prénom},{age}\n")