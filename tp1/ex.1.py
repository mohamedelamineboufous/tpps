Ls = [36.8, 37.1, 37.5, 38.2, 37.9, 37.4]
print(Ls)
print(Ls[0])
print(Ls[5])
print(Ls[2])
Ls.append(37.2)
print(Ls)
Ls.insert(1, 37.0)
print(Ls)
Ls.pop(3)
print(len(Ls))
R = sum(Ls) / len(Ls)
print(R)
print(max(Ls))
print(min(Ls))
for C in Ls:
    if C > 37.5:
        print(C)