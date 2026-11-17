montant_initial = float(input("Entrez le montant de l'item avant les taxes: "))
if montant_initial < 50:
    rabais = 0
elif montant_initial <= 100:
    rabais = 5
else:
    rabais = 10
montant_rabais = montant_initial * (rabais / 100)
montant_totale_rabais = montant_initial - montant_rabais
taxe = montant_totale_rabais * 0.13
total = montant_totale_rabais + taxe
print(f"Le montant initial: {montant_initial:.2f} $")
print(f"Le pourcentage de rabais: {rabais} %")
print(f"Le montant économisé : {montant_rabais:.2f} $")
print(f"Le montant apres les rabais : {montant_totale_rabais:.2f} $")
print(f"Taxe (13 %) : {taxe:.2f} $")
print(f"le Total final : {total:.2f} $")