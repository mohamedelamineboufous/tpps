Eq = {"ECG001": "Fonctionnel", "IRM001": "En maintenance", "SCN001": "Fonctionnel", "ECH001": "Hors service"}
# Question 1
print(Eq)
# Question 2
print(Eq["IRM001"])
# Question 3
Eq["DEF001"] = "Fonctionnel"
# Question 4
Eq["ECH001"] = "En maintenance"
# Question 5
del Eq["SCN001"]
# Question 6
S = 0
for I in Eq:
    if Eq[I] == "Fonctionnel":
        print(I)
        S = S + 1
# Question 7
print(len(Eq))
# Question 8
print(S)