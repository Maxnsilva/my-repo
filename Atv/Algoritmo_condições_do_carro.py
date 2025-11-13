#Algoritmo que checa se o carro está apto para viagem
fuel = int (input("enter your fuel level "))
punctured_tires = str (input("are the tires punctured? (answer with Y or N) "))
if fuel > 10 and punctured_tires == "N":
    print("Your car is ready to travel👍")
else:
    print("Your car needs maintenance🔧")