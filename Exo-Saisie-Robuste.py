def saisir_age():
    age = int(input("Veuillez entrer votre âge "))
    if age < 0:
        raise ValueError("L'age ne peut pas être négatif !")
    elif age > 120:
        raise ValueError("L'age entré est absurde ! ")
    return f"Age Valide: {age}"


while True:
    try:
        age = saisir_age()
        print(f"Age valide : {age}")
        break
    except ValueError as e:
        print(f"Erreur: {e}")