taille = int(input("Entrez ta taille: "))
age = int(input("Entrez age: "))
a_interdiction = False
if (taille >= 140 or age >= 12) and not a_interdiction:
    print("Accès permis")
else:
    print("Accès refusé")