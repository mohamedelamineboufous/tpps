A = [36.8, 37.2, 37.0, 36.9]
B = [37.1, 38.0, 37.5, 37.3]
# Question 1
A.extend(B)
D = A.copy()
print(D)
# Question 2
print(sum(D) / len(D))
# Question 3
print(max(D))
# Question 4
print(min(D))
# Question 5
for C in D:
    if C > 37.5:
        print(C)
# Question 6
print(sorted(D))