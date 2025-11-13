#algoritmo que verifica o sexo e altura
gender = str (input("Whats your gender? (F for female and M for male)"))
height = float(input("How tall are you? "))
if gender == "M" and height >= 1.70 or gender == "F" and height >= 1.60:
    print("Youre fit for military service.")
else:
    print("You doesnt fit for military service.")