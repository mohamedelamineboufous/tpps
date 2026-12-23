# Question 1
A1 = (72, 75, 78, 80)
A2 = (74, 76, 79, 82)
if A1 == A2:
    print("Les deux tuples sont identiques")
else:
    print("Les deux tuples sont différents")
# Question 2
A3 = A1 + A2
print(A3)
# Question 3
print(A1)
print(A2)
# Question 4
Q = sum(A1) / len(A1)
W = sum(A2) / len(A2)
print(Q)
print(W)
# Question 5
if Q < W:
    print("La moyenne de A1 est la plus petite")
else:
    print("La moyenne de A2 est la plus petite")