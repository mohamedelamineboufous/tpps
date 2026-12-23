S = input("Entrez une phrase du domaine biomédical : ")
# Question 1
print(S)
# Question 2
print(S.lower())
# Question 3
print(len(S))
# Question 4
X = 1
for I in S:
    if I == " ":
        X = X + 1
print(X)
# Question 5
Z = 0
for I in S.lower():
    if I == "a" or I == "e" or I == "i" or I == "o" or I == "u" or I == "y":
        Z = Z + 1
print(Z)
# Question 6
for I in S.split():
    print(I)
# Question 7
R = 0
for I in S.split():
    if len(I) > R:
        R = len(I)
print(R)