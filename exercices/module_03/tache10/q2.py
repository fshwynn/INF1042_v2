celsius = float(input("Entrez la température en Celsius: "))
if celsius < -273.15:
    print("Erreur: La température ne peut pas etre inférieure a zéro (-273.15 °C).")
else:
    fahrenheit = (celsius * 9 / 5) + 32
    kelvin = celsius + 273.15
    print(f"{celsius} °C = {fahrenheit:.2f} °F = {kelvin:.2f} K")