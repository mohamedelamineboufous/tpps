P = {"P001": {"nom": "Ahmed", "age": 25, "temperature": 37.1},
     "P002": {"nom": "Sara", "age": 30, "temperature": 36.8},
     "P003": {"nom": "Youssef", "age": 40, "temperature": 37.5}}
# Question 1
print(P["P001"])
print(P["P002"])
print(P["P003"])
# Question 2
print(P["P002"]["nom"])
# Question 3
print(P["P003"]["temperature"])
# Question 4
P["P004"] = {"nom": "Mohamed", "age": 18, "temperature": 37.3}
# Question 5
P["P001"]["age"] = 27
# Question 6
S = 0
for I in P:
    S = S + P[I]["temperature"]
print(S / len(P))
# Question 7
for I in P:
    if P[I]["temperature"] > 37.0:
        print(I)
# Question 8
print(len(P))