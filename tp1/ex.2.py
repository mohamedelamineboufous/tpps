# Question 1
Lst = [72, 75, 80, 78, 85, 90, 76, 82]
# Question 3
Lst.sort()
print(Lst)
# Question 4
Lst.reverse()
print(Lst)
# Question 5
I = 0
for C in Lst:
    if C == 80:
        I = I + 1
print(I)
# Question 6
if 90 in Lst:
    print("La valeur 90 se trouve dans la liste")
else:
    print("La valeur 90 ne se trouve pas dans la liste")
# Question 7
Lst_1 = []
for C in Lst:
    if C >= 80:
        Lst_1.append(C)
print(Lst_1)
# Question 8
print("La fréquence moyenne est :", sum(Lst) / len(Lst))