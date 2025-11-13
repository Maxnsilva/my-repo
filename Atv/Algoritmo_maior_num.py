#Algoritmo para descobrir o menor e o maior entre 3 números

num1 = int(input("type a number: "))
num2 = int(input("type another one: "))
num3 = int(input("type just another one: "))

#for the biggest one
if num1 > num2 > num3:
    print("the biggest number is the first one")
elif num2 > num1 > num3:
    print("the biggest number is the second one")
elif num1 == num2 == num3:
    print("all numbers are the same")
else:
    print("the biggest number is the third one")

#for the smallest one

if num1 < num2 < num3:
    print("the smallest number is the first one")
elif num2 < num1 < num3:
    print("the smallest number is the second one")
    