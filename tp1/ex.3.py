# Question 1
Equip = ["ECG", "IRM", "Scanner", "Échographe", "Moniteur multiparamétrique"]
print("Voici les équipements disponibles :")
# Question 2
Equip.append("Défibrillateur")
print(Equip)
# Question 3
Equip.pop(2)
print(Equip)
# Question 4
for C in Equip:
    if C == "ECG":
        print("L'appareil ECG est disponible")
# Question 5
for C in Equip:
    if len(C) >= 8:
        print(C)
# Question 6
print("Nombre total d'équipements :", len(Equip))
# Question 7
Equip_new = Equip.copy()
print(Equip_new)
# Question 8
print(Equip_new, Equip)