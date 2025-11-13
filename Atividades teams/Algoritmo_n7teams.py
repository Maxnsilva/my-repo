#algoritmo que detecta faixa etarias
age = int(input("How old are you? "))
if age <=12 and age >= 1:
    print("youre a child.")
elif age <=17 and age >=13:
    print("youre a teenager")
elif age <=25 and age >=18:
    print("youre a young adult")
elif age <=59 and age >=26:
    print("youre a mature adult")
elif age >= 60:
    print("youre an elderly")
else:
    print("invalid entry, please try again")
