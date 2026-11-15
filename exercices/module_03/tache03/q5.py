import random
options = ["Roche", "Papier", "Ciseaux"]
choix_ordi = random.choice(options)
choix = random.choice(options)
choix_utillisateur = input("Choisiser un (Roche, Papier ou Ciseaux): ")

if choix_utillisateur == choix_ordi:
    print (f"Égalité! L'ordinateur avait choisi : {choix_ordi}")

elif (choix_utillisateur == "Roche" and choix_ordi == "Ciseaux"):
    print (f"Tu as gagner! L'ordinateur avait choisi : {choix_ordi}")
elif (choix_utillisateur == "Papier" and choix_ordi == "Roche"):
    print (f"Tu as gagner! L'ordinateur avait choisi : {choix_ordi}")
elif (choix_utillisateur == "Ciseaux" and choix_ordi == "Papier"):
    print(f"Tu as gagné! L'ordinateur avait choisi : {choix_ordi}")

elif (choix_ordi == "Roche" and choix_utillisateur == "Ciseaux"):
    print(f"L'ordi gagner! L'ordinateur avait choisi : {choix_ordi}")
elif (choix_ordi == "Papier" and choix_utillisateur == "Roche"):
    print(f"L'ordi gagner! L'ordinateur avait choisi : {choix_ordi}")
elif(choix_ordi == "Ciseaux" and choix_utillisateur == "Papier"):
    print(f"L'ordi gagner! L'ordinateur avait choisi : {choix_ordi}")
else:
    print ("Invalide")