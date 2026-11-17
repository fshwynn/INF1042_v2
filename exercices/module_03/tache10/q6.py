import math
electrique = input("Le véhicule est-il électrique?: ")
duree = float(input("Entrez le nombre d'heures de stationnement: "))
heures_chargée = math.ceil(duree)
if heures_chargée <= 0:
    prix_avant_rabais = 0.0
elif heures_chargée == 1:
    prix_avant_rabais = 4.00
else:
    prix_avant_rabais = 4.00 + (heures_chargée - 1) * 2.50
if prix_avant_rabais > 20.00:
    prix_avant_rabais = 20.00
if electrique == "oui":
    rabais = prix_avant_rabais * 0.20
else:
    rabais = 0.0
total_final = prix_avant_rabais - rabais
print(f"Durée: {duree} heures")
print(f"Heures chargée: {heures_chargée}")
print(f"Prix avant rabais: {prix_avant_rabais:.2f}$")
print(f"Rabais véhicule électrique: {rabais:.2f}$")
print(f"Total: {total_final:.2f}$")