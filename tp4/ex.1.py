A = {"id": "P001", "nom": "Ahmed", "age": 25, "taille": 1.75, "poids": 70.5, "groupe_sanguin": "O+"}
# Question 1
print(A)
# Question 2
print(A["nom"])
# Question 3
print(A["age"])
# Question 4
print(A["groupe_sanguin"])
# Question 5
A["poids"] = 72.0
# Question 6
A["sexe"] = "M"
# Question 7
del A["taille"]
# Question 8
print(A.keys())
# Question 9
print(A.values())
# Question 10
for I in A:
    print(I)