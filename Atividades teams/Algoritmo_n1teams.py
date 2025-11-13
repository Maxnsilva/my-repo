#Algoritmo para identificar a idade p votação. (obrigatório 18-69, opcional 16-17 ou 70+ e quem não pode -16)
age = int (input("enter your age: "))
if age >= 18 and age <= 69:
    print("mandatory voting")
elif age > 15 and age < 18 or age >= 70:
    print("Optional voting")
elif age < 16:
    print("Cannot vote")
