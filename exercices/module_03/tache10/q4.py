import random
tirages = int(input("Combien de tirages voulez vous? "))
x1 = 0
x2 = 0
x3 = 0
x4 = 0
for i in range(tirages):
    resultat = random.randint(1, 4)
    if resultat == 1:
        x1 += 1
    elif resultat == 2:
        x2 += 1
    elif resultat == 3:
        x3 += 1
    elif resultat == 4:
        x4 += 1
if tirages > 0:
    y1 = (x1 / tirages) * 100
    y2 = (x2 / tirages) * 100
    y3 = (x3 / tirages) * 100
    y4 = (x4 / tirages) * 100
    print(f"1 : {x1} fois — {y1:.1f} %")
    print(f"2 : {x2} fois — {y2:.1f} %")
    print(f"3 : {x3} fois — {y3:.1f} %")
    print(f"4 : {x4} fois — {y4:.1f} %")
    apiration = max(x1, x2, x3, x4)
    frequents = []
    if x1 == apiration: frequents.append(1)
    if x2 == apiration: frequents.append(2)
    if x3 == apiration: frequents.append(3)
    if x4 == apiration: frequents.append(4)
    print(f"Nombre tiré le plus souvent: {frequents} ({apiration} fois)")
else:
    print("Aucun tirage etait fait.")