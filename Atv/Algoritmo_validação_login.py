#Algoritmo para validar o acesso do usuário
username = str (input("please type an username: "))
password = int (input("enter your password: "))
if username == "admin" and password == 12345:
    print("Logged succefully")
else:
    print("Invalid")