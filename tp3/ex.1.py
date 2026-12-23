A = {"P001", "P002", "P003", "P004", "P005"}
B = {"P003", "P004", "P006", "P007"}
# Question 1
print(A)
# Question 2
print(B)
# Question 3
for C in A:
    for J in B:
        if C == J:
            print(J)
# Question 4
Ls = []
print(A.difference(B))
# Question 5
print(B.difference(A))
# Question 6
Ls.append(A.difference(B))
Ls.append(B.difference(A))
print(Ls)