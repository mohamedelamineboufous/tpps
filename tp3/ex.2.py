Id = ["EQ001", "EQ002", "EQ003", "EQ002", "EQ004", "EQ001", "EQ005", "EQ003"]
# Question 1
Id2 = set(Id)
# Question 2
print(Id2)
# Question 3
print(len(Id2))
# Question 4
if len(Id) > len(Id2):
    print("La liste contient des doublons")
# Question 5
for C in Id:
    for J in Id2:
        if C == J:
            print(C)