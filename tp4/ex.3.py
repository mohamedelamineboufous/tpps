C = {"temperature": 37.2, "frequence_cardiaque": 78, "frequence_respiratoire": 16, "saturation_oxygene": 98}
# Question 1
print(C)
# Question 2
print(C["temperature"])
# Question 3
C["frequence_cardiaque"] = 82
# Question 4
C["pression_arterielle"] = 0
# Question 5
print(C)
# Question 6
print(sum(C.values()) / len(C.values()))
# Question 7
Ls = []
for K in C.keys():
    Ls.append(K)
print(Ls)