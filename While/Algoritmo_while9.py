"""
Sequência fibonacci
soma dos dois números anteriores começando por 0 e 1
{0, 1, 1, 2, 3, 5, 8, 13...}
"""
num= int(input("digite um número: "))
a = 0
b = 1
i= 1
while i < num:
    print(a)
    a,b = b,a+b
    i += 1