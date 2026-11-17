import random

options = ["roche", "papier", "ciseaux"]
victoires = 0
defaites = 0
egalites = 0
print("Bienvenue a Roche Papier Ciseaux ! (Tape 'quitter' pour sortir du jeux)")
while True:
    choix_joueur = input("Votre choix (roche, papier, ciseaux) : ")
    if choix_joueur == "quitter":
        break
    if choix_joueur == "Quitter":
        break
    if choix_joueur not in options:
        print("CHOIX INVALID, SVP RETAPER")
        continue

    choix_ordi = random.choice(options)
    print(f"Choix du joueur : {choix_joueur} | Choix de l'ordinateur : {choix_ordi}")

    if choix_joueur == choix_ordi:
        print("Égalité !")
        egalites += 1
    elif (choix_joueur == "roche" and choix_ordi == "ciseaux"):
        print(f"Tu as gagner! L'ordinateur avait choisi : {choix_ordi}")
        victoires += 1
    elif (choix_joueur == "papier" and choix_ordi == "roche"):
        print(f"Tu as gagner! L'ordinateur avait choisi : {choix_ordi}")
        victoires += 1
    elif (choix_joueur == "ciseaux" and choix_ordi == "papier"):
        print(f"Tu as gagné! L'ordinateur avait choisi : {choix_ordi}")
        victoires += 1

    elif (choix_ordi == "roche" and choix_joueur == "ciseaux"):
        print(f"L'ordi gagner! L'ordinateur avait choisi : {choix_ordi}")
        defaites += 1
    elif (choix_ordi == "papier" and choix_joueur == "roche"):
        print(f"L'ordi gagner! L'ordinateur avait choisi : {choix_ordi}")
        defaites += 1
    elif (choix_ordi == "ciseaux" and choix_joueur == "papier"):
        print(f"L'ordi gagner! L'ordinateur avait choisi : {choix_ordi}")
        defaites += 1

total_parties = victoires + defaites + egalites

print("Resumer de la partie")
print(f"Victoires : {victoires}")
print(f"Défaites : {defaites}")
print(f"Égalités : {egalites}")
print(f"Total des parties : {total_parties}")