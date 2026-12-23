A = {"Python", "C", "SQL", "Git"}
B = {"Python", "Java", "SQL", "Linux"}
# Question 1
Ls = []
for I in A:
    for J in B:
        if I == J:
            Ls.append(I)
print(Ls)
# Question 2
Q = A.difference(B)
print(Q)
# Question 3
W = B.difference(A)
print(W)
# Question 4
Ls.append(Q)
Ls.append(W)
print(Ls)
# Question 5
print(A.issuperset(B))