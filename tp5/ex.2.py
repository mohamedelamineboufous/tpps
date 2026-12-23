R = """Patient : Ahmed
Examen : ECG
Frequence cardiaque : 78
Resultat : Normal"""
# Question 1
print(R)
# Question 2
print(len(R))
# Question 3
print(R.find("ECG"))
# Question 4
print(R.index("Normal"))
# Question 5
L = R.replace("Normal", "À vérifier")
print(L)
# Question 6
print(L.splitlines())