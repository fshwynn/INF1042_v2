age = int(input(f"Entrez votre age: "))
a_un_billet = True
acces_autorise = (age >= 18) and a_un_billet
print(acces_autorise)