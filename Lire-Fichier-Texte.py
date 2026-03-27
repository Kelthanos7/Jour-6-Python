try:
    with open("notes.txt", "r", encoding="utf-8") as fichier:
        notes = [int(ligne.strip()) for ligne in fichier]
        print(notes)
        moyenne = sum(notes)/len(notes)
        print("La moyenne est : ",(moyenne))
except FileNotFoundError:
    print("Fichier introuvable")
finally:
    print("Opération terminée.")